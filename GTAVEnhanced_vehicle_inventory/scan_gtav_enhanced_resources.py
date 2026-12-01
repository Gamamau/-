#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, mmap, os, sys, traceback
from pathlib import Path
TARGET_EXTS = {".yft", ".ytd", ".ydr", ".ydd", ".ybn"}

def patch_reader(root):
    source = root / "rpf_enhanced" / "rpf.py"
    text = source.read_text(encoding="utf-8")
    if "mmap.mmap(f.fileno()" in text: return
    old_import = "import enum\nimport struct"
    if old_import not in text: raise RuntimeError("Неизвестная версия RPF reader: блок импортов изменился.")
    text = text.replace(old_import, "import enum\nimport mmap\nimport struct", 1)
    old = '            with open(self.path, "rb") as f:\n                self._data = f.read()'
    new = '            with open(self.path, "rb") as f:\n                self._data = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)'
    if old not in text: raise RuntimeError("Не удалось включить mmap для больших архивов.")
    source.write_text(text.replace(old, new, 1), encoding="utf-8")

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
