#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, mmap, os, struct, sys, traceback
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
        rpf_text = rpf_text.replace("import enum\nimport struct", "import enum\nimport mmap\nimport struct", 1)
    old_read = '            with open(self.path, "rb") as f:\n                self._data = f.read()'
    new_read = '            with open(self.path, "rb") as f:\n                self._data = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)'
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
        keys_text = keys_text.replace(field, field + "\n    pc_lut: bytes", 1)
        marker = "    tables_blob = inflated[_NG_KEYS_LEN:_NG_KEYS_LEN + _NG_TABLES_LEN]"
        if marker not in keys_text: raise RuntimeError("Не найден участок извлечения NG-таблиц.")
        keys_text = keys_text.replace(marker, marker + "\n    pc_lut = inflated[_NG_KEYS_LEN + _NG_TABLES_LEN:_INFLATED_LEN - _AWC_LEN]", 1)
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

    def find_ng_key_override(blob, archive_name, archive_size):
        if len(blob) < 32 or bytes(blob[:4]) != b"7FPR":
            return None
        _, entry_count, names_length, encryption = struct.unpack_from("<IIII", blob, 0)
        if encryption != 0x0FEFFFFF or entry_count < 1:
            return None
        entries_end = 16 + entry_count * 16
        names_end = entries_end + names_length
        if names_end > len(blob) or names_length < 1:
            return None
        encrypted_first = bytes(blob[16:32])
        original_selector = crypto.get_ng_key_index
        expected = original_selector(archive_name, archive_size)

        def root_entry_is_valid(index):
            crypto.get_ng_key_index = lambda _name, _length, i=index: i
            first = crypto.decrypt_ng(encrypted_first, keys, archive_name, archive_size)
            name_offset, ident, child_index, child_count = struct.unpack("<IIII", first)
            return (ident == 0x7FFFFF00
                    and name_offset < names_length
                    and child_index <= entry_count
                    and child_count <= entry_count
                    and child_index + child_count <= entry_count)

        try:
            try:
                if root_entry_is_valid(expected):
                    return None
            except Exception:
                pass
            for index in range(101):
                if index == expected:
                    continue
                try:
                    if root_entry_is_valid(index):
                        return index
                except Exception:
                    continue
            return None
        finally:
            crypto.get_ng_key_index = original_selector

    def open_archive(path=None, data=None, name=None, start=0, file_size=None):
        if data is None:
            archive_path = Path(path)
            archive_name = name or archive_path.name
            archive_size = archive_path.stat().st_size
            with archive_path.open("rb") as fh:
                with mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as mapped:
                    override = find_ng_key_override(mapped, archive_name, archive_size)
        else:
            archive_name = name or "memory"
            archive_size = file_size if file_size is not None else len(data)
            override = find_ng_key_override(data, archive_name, archive_size)
        original_selector = crypto.get_ng_key_index
        if override is not None:
            crypto.get_ng_key_index = lambda _name, _length, i=override: i
            print(f"  Recovered NG key index for {archive_name}: {override}", flush=True)
        try:
            if data is None:
                return Archive(path, keys=keys, name=name, start=start, file_size=file_size)
            return Archive(path=path, keys=keys, data=data, name=name, start=start, file_size=archive_size)
        finally:
            crypto.get_ng_key_index = original_selector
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
                        if data[:4] != b"7FPR": continue
                        sub = open_archive(path=ent.path, data=data, name=ent.name, start=0, file_size=len(data))
                        stats["nested"] += 1
                        scan(sub, label, (nested_label+"/" if nested_label else "")+ent.path, depth+1)
                    except Exception as exc: errors.writerow([label+"::"+ent.path, str(exc)])
        for i,row in enumerate(rows,1):
            rel = row["relative_path"].replace("/",os.sep).replace("\\",os.sep)
            path = game / rel; label = row["relative_path"]
            print(f"[{i}/{len(rows)}] {label}", flush=True)
            if not path.is_file(): stats["failed"]+=1; errors.writerow([label,"Файл архива не найден"]); continue
            try:
                arc = open_archive(path=path); scan(arc,label)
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
