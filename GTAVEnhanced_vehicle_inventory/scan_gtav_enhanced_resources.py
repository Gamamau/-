#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, mmap, os, sys, traceback
from pathlib import Path
TARGET_EXTS = {".yft", ".ytd", ".ydr", ".ydd", ".ybn"}

def patch_reader(root):
    # The upstream reader currently selects NG keys with Jenkins hashing.
    # CodeWalker's GTA5Hash.CalculateHash actually uses the 256-byte PC_LUT
    # extracted from magic.dat. Preserve that table and use the exact algorithm.
    rpf_source = root / "rpf_enhanced" / "rpf.py"
    rpf_text = rpf_source.read_text(encoding="utf-8")
    rpf_text = rpf_text.replace("NG = 0x0FFFFFFE", "NG = 0x0FEFFFFF")
    if "import mmap" not in rpf_text:
        rpf_text = rpf_text.replace("import enum\\nimport struct", "import enum\\nimport mmap\\nimport struct", 1)
    old_read = '            with open(self.path, "rb") as f:\\n                self._data = f.read()'
    new_read = '            with open(self.path, "rb") as f:\\n                self._data = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)'
    if old_read in rpf_text:
        rpf_text = rpf_text.replace(old_read, new_read, 1)
    if "mmap.mmap(f.fileno()" not in rpf_text:
        raise RuntimeError("Не удалось включить mmap для больших архивов.")
    rpf_source.write_text(rpf_text, encoding="utf-8")

    keys_source = root / "rpf_enhanced" / "keys.py"
    keys_text = keys_source.read_text(encoding="utf-8")
    if "pc_lut: bytes" not in keys_text:
        field = "    ng_decrypt_tables: list[list[list[list[int]]]]  # [17][16][256] of u32"
        if field not in keys_text: raise RuntimeError("Не найдена структура GtaKeys для добавления PC_LUT.")
        keys_text = keys_text.replace(field, field + "\\n    pc_lut: bytes", 1)
        marker = "    tables_blob = inflated[_NG_KEYS_LEN:_NG_KEYS_LEN + _NG_TABLES_LEN]"
        if marker not in keys_text: raise RuntimeError("Не найден участок извлечения NG-таблиц.")
        keys_text = keys_text.replace(marker, marker + "\\n    pc_lut = inflated[_NG_KEYS_LEN + _NG_TABLES_LEN:_INFLATED_LEN - _AWC_LEN]", 1)
        old_return = "    return GtaKeys(aes_key=aes_key, ng_keys=ng_keys, ng_decrypt_tables=tables)"
        new_return = "    return GtaKeys(aes_key=aes_key, ng_keys=ng_keys, ng_decrypt_tables=tables, pc_lut=pc_lut)"
        if old_return not in keys_text: raise RuntimeError("Не найден конструктор GtaKeys.")
        keys_text = keys_text.replace(old_return, new_return, 1)
        keys_source.write_text(keys_text, encoding="utf-8")

    crypto_source = root / "rpf_enhanced" / "crypto.py"
    crypto_text = crypto_source.read_text(encoding="utf-8")
    if "def set_gta_hash_lut" not in crypto_text:
        old_hash = '''def get_ng_key_index(name: str, length: int) -> int:
    """Index into the 101-key table, matching `GTACrypto.GetNGKey`."""
    h = _jenkins_lower(name)
    return (h + length + 101 - 40) % 101
'''
        new_hash = '''_GTA_HASH_LUT = None


def set_gta_hash_lut(lut: bytes) -> None:
    global _GTA_HASH_LUT
    _GTA_HASH_LUT = bytes(lut)


def _gta5_hash(name: str) -> int:
    if _GTA_HASH_LUT is None:
        raise RuntimeError("CodeWalker GTA5Hash requires PC_LUT from magic.dat")
    result = 0
    for ch in name:
        code = ord(ch)
        if code >= len(_GTA_HASH_LUT):
            raise ValueError(f"Unsupported non-byte archive name character: {ch!r}")
        temp = (1025 * (_GTA_HASH_LUT[code] + result)) & 0xFFFFFFFF
        result = ((temp >> 6) ^ temp) & 0xFFFFFFFF
    nine = (9 * result) & 0xFFFFFFFF
    return (32769 * ((nine >> 11) ^ nine)) & 0xFFFFFFFF


def get_ng_key_index(name: str, length: int) -> int:
    """Index into the 101-key table using CodeWalker's GTA5Hash.CalculateHash."""
    h = _gta5_hash(name)
    return (h + length + 101 - 40) % 101
'''
        if old_hash not in crypto_text: raise RuntimeError("Не найден исходный выбор NG-ключа.")
        crypto_text = crypto_text.replace(old_hash, new_hash, 1)
        crypto_source.write_text(crypto_text, encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    for arg in ("game", "archives-csv", "output", "errors", "reader"): ap.add_argument("--"+arg, required=True)
    a = ap.parse_args()
    game = Path(a.game); exe = game / "GTA5_Enhanced.exe"
    if not exe.is_file(): raise SystemExit(f"Не найден файл игры: {exe}")
    patch_reader(Path(a.reader)); sys.path.insert(0, a.reader)
    from rpf_enhanced.keys import GtaKeys
    from rpf_enhanced.rpf import Archive, FileEntry, BinaryFileEntry
    print("Извлекаю ключи из GTA5_Enhanced.exe (один раз)...", flush=True)
    keys = GtaKeys.from_enhanced_exe(str(exe))
    import rpf_enhanced.crypto as crypto
    crypto.set_gta_hash_lut(keys.pc_lut)
    print("NG key selector: CodeWalker GTA5Hash + PC_LUT", flush=True)
    with open(a.archives_csv, encoding="utf-8-sig", newline="") as f: rows = list(csv.DictReader(f))
    if not rows or "relative_path" not in rows[0]: raise SystemExit("В CSV не найдена колонка relative_path.")
    outpath, errpath = Path(a.output), Path(a.errors)
    outpath.parent.mkdir(parents=True, exist_ok=True); errpath.parent.mkdir(parents=True, exist_ok=True)
    stats = {"ok":0, "failed":0, "nested":0, "resources":0}
    with outpath.open("w", encoding="utf-8-sig", newline="") as outf, errpath.open("w", encoding="utf-8-sig", newline="") as errf:
        writer = csv.DictWriter(outf, fieldnames=["archive","nested_archive","internal_path","file_name","extension","stored_size","resource_type"])
        writer.writeheader(); errors = csv.writer(errf); errors.writerow(["archive","error"])
        def scan(arc, label, nested_label="", depth=0):
            if depth > 5: return
            for ent in arc.all_entries:
                if not isinstance(ent, FileEntry): continue
                ext = Path(ent.name).suffix.lower()
                if ext in TARGET_EXTS:
                    writer.writerow({"archive":label,"nested_archive":nested_label,"internal_path":ent.path,"file_name":ent.name,"extension":ext,"stored_size":getattr(ent,"file_size",""),"resource_type":"vehicle_fragment/model" if ext==".yft" else ("texture_dictionary" if ext==".ytd" else "drawable_or_collision")})
                    stats["resources"] += 1
                if ext == ".rpf" and isinstance(ent, BinaryFileEntry):
                    try:
                        data = arc.extract(ent)
                        if data[:4] != b"RPF7": continue
                        sub = Archive(path=ent.path, keys=keys, data=data, name=ent.name, start=0, file_size=len(data))
                        stats["nested"] += 1
                        scan(sub, label, (nested_label+"/" if nested_label else "")+ent.path, depth+1)
                    except Exception as exc: errors.writerow([label+"::"+ent.path, str(exc)])
        for i,row in enumerate(rows,1):
            rel = row["relative_path"].replace("/",os.sep).replace("\\",os.sep)
            path = game / rel; label = row["relative_path"]
            print(f"[{i}/{len(rows)}] {label}", flush=True)
            if not path.is_file(): stats["failed"]+=1; errors.writerow([label,"Файл архива не найден"]); continue
            try:
                arc = Archive(path, keys=keys); scan(arc,label)
                if isinstance(getattr(arc,"_data",None),mmap.mmap): arc._data.close()
                stats["ok"]+=1
            except Exception as exc:
                stats["failed"]+=1; errors.writerow([label,repr(exc)]); print("  ОШИБКА:",exc,flush=True)
    print("\nГОТОВО")
    print(f"Архивов успешно: {stats['ok']}; ошибок: {stats['failed']}; вложенных RPF: {stats['nested']}")
    print(f"Найдено ресурсов (.yft/.ytd/.ydr/.ydd/.ybn): {stats['resources']}")
    print("CSV:",outpath); print("Ошибки:",errpath)
    return 0 if stats["failed"]==0 else 2

if __name__=="__main__":
    try: raise SystemExit(main())
    except Exception: traceback.print_exc(); raise
