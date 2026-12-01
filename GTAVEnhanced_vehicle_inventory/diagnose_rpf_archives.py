#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, mmap, os, struct, sys, traceback
from pathlib import Path

PROBLEM_ARCHIVES = [
    "x64c.rpf",
    "x64e.rpf",
    "x64q.rpf",
    "update\\x64\\dlcpacks\\mpChristmas2018\\dlc.rpf",
    "update\\x64\\dlcpacks\\mpHeist\\dlc.rpf",
    "x64\\audio\\sfx\\SS_AC.rpf",
    "x64\\audio\\sfx\\S_FULL_AMB_F.rpf",
]

def patch_reader(reader: Path) -> None:
    # Correct the enum, map large archives without copying them into RAM,
    # and restore CodeWalker's GTA5Hash lookup table for NG key selection.
    rpf_source = reader / "rpf_enhanced" / "rpf.py"
    rpf_text = rpf_source.read_text(encoding="utf-8")
    rpf_text = rpf_text.replace("NG = 0x0FFFFFFE", "NG = 0x0FEFFFFF")
    if "import mmap" not in rpf_text:
        rpf_text = rpf_text.replace("import enum\nimport struct", "import enum\nimport mmap\nimport struct", 1)
    old_read = '            with open(self.path, "rb") as f:\n                self._data = f.read()'
    new_read = '            with open(self.path, "rb") as f:\n                self._data = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)'
    if old_read in rpf_text:
        rpf_text = rpf_text.replace(old_read, new_read, 1)
    if "mmap.mmap(f.fileno()" not in rpf_text:
        raise RuntimeError("Cannot patch reader for memory-mapped access.")
    rpf_source.write_text(rpf_text, encoding="utf-8")

    keys_source = reader / "rpf_enhanced" / "keys.py"
    keys_text = keys_source.read_text(encoding="utf-8")
    if "pc_lut: bytes" not in keys_text:
        field = "    ng_decrypt_tables: list[list[list[list[int]]]]  # [17][16][256] of u32"
        if field not in keys_text:
            raise RuntimeError("Cannot locate GtaKeys dataclass field.")
        keys_text = keys_text.replace(field, field + "\n    pc_lut: bytes", 1)
        marker = "    tables_blob = inflated[_NG_KEYS_LEN:_NG_KEYS_LEN + _NG_TABLES_LEN]"
        if marker not in keys_text:
            raise RuntimeError("Cannot locate NG table extraction.")
        keys_text = keys_text.replace(marker, marker + "\n    pc_lut = inflated[_NG_KEYS_LEN + _NG_TABLES_LEN:_INFLATED_LEN - _AWC_LEN]", 1)
        old_return = "    return GtaKeys(aes_key=aes_key, ng_keys=ng_keys, ng_decrypt_tables=tables)"
        new_return = "    return GtaKeys(aes_key=aes_key, ng_keys=ng_keys, ng_decrypt_tables=tables, pc_lut=pc_lut)"
        if old_return not in keys_text:
            raise RuntimeError("Cannot locate GtaKeys constructor.")
        keys_text = keys_text.replace(old_return, new_return, 1)
        keys_source.write_text(keys_text, encoding="utf-8")

    crypto_source = reader / "rpf_enhanced" / "crypto.py"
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
        if old_hash not in crypto_text:
            raise RuntimeError("Cannot locate upstream NG key selector.")
        crypto_text = crypto_text.replace(old_hash, new_hash, 1)
        crypto_source.write_text(crypto_text, encoding="utf-8")

def main() -> int:
    ap = argparse.ArgumentParser(description="Diagnose GTA V Enhanced RPF headers and TOC decryption.")
    ap.add_argument("--game", required=True)
    ap.add_argument("--archives-csv", required=True)
    ap.add_argument("--reader", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--errors-csv", default="")
    args = ap.parse_args()

    game, reader = Path(args.game), Path(args.reader)
    patch_reader(reader)
    sys.path.insert(0, str(reader))
    from rpf_enhanced.keys import GtaKeys
    import rpf_enhanced.rpf as rpf
    import rpf_enhanced.crypto as crypto

    with open(args.archives_csv, encoding="utf-8-sig", newline="") as f:
        inventory = {row["relative_path"].replace("/", "\\"): row for row in csv.DictReader(f)}
    targets = list(PROBLEM_ARCHIVES)
    if args.errors_csv and Path(args.errors_csv).is_file():
        with open(args.errors_csv, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                name = row.get("archive", "").split("::", 1)[0].replace("/", "\\")
                if name and name not in targets:
                    targets.append(name)
    # A known-good control archive helps distinguish a global key issue from per-archive issues.
    if "x64a.rpf" in inventory:
        targets.append("x64a.rpf")

    print("Deriving GTA V Enhanced keys...", flush=True)
    keys = GtaKeys.from_enhanced_exe(game / "GTA5_Enhanced.exe")
    crypto.set_gta_hash_lut(keys.pc_lut)
    print("NG key selector: CodeWalker GTA5Hash + PC_LUT", flush=True)
    original_build_tree = rpf.Archive._build_tree
    rpf.Archive._build_tree = lambda self: None

    fields = [
        "archive", "file_exists", "file_size", "header_magic", "version_ok",
        "entry_count", "names_length", "encryption_raw", "encryption_mode",
        "first_entry_class", "first_entry_name", "first_entry_h1", "first_entry_h2",
        "directory_entries", "binary_entries", "resource_entries", "rpf_binary_entries",
        "rpf_resource_entries", "vehicle_resource_entries", "root_is_directory",
        "candidate_name_used", "candidate_root_class", "candidate_root_name",
        "candidate_root_h1", "candidate_root_h2", "expected_key_index_basename", "expected_key_index_relative", "bruteforce_root_key_index", "bruteforce_root_name", "raw_toc_first16", "diagnostic_error"
    ]
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for index, rel in enumerate(dict.fromkeys(targets), 1):
            path = game / rel
            row = {k: "" for k in fields}
            row.update(archive=rel, file_exists=path.is_file())
            if not path.is_file():
                w.writerow(row); continue
            size = path.stat().st_size
            row["file_size"] = size
            try:
                with path.open("rb") as fh:
                    head = fh.read(16)
                if len(head) == 16:
                    magic, count, names_len, enc_raw = struct.unpack("<IIII", head)
                    row.update(header_magic=f"0x{magic:08X}", version_ok=(magic == 0x52504637),
                               entry_count=count, names_length=names_len,
                               encryption_raw=f"0x{enc_raw:08X}",
                               encryption_mode={0x04E45504F:"OPEN",0x0FFFFFF9:"AES",0x0FEFFFFF:"NG",0x0FFFFFFF:"DEFAULT"}.get(enc_raw,"UNKNOWN"))
                else:
                    row["raw_toc_first16"] = "header shorter than 16 bytes"
                    w.writerow(row); continue

                # Record the correct CodeWalker key index before opening the archive.
                row["expected_key_index_basename"] = crypto.get_ng_key_index(path.name, size)
                row["expected_key_index_relative"] = crypto.get_ng_key_index(rel, size)
                # First attempt: exact path/basename behavior used by the current scanner.
                arc = rpf.Archive(path, keys=keys)
                entries = arc.all_entries
                from rpf_enhanced.rpf import DirEntry, BinaryFileEntry, ResourceFileEntry
                row["raw_toc_first16"] = bytes(arc._data[16:32]).hex()
                row["first_entry_class"] = type(entries[0]).__name__ if entries else "NO_ENTRIES"
                if entries:
                    first = entries[0]
                    row.update(first_entry_name=first.name, first_entry_h1=f"0x{first.field_h1:08X}",
                               first_entry_h2=f"0x{first.field_h2:08X}", root_is_directory=isinstance(first, DirEntry))
                row["directory_entries"] = sum(isinstance(e, DirEntry) for e in entries)
                row["binary_entries"] = sum(isinstance(e, BinaryFileEntry) for e in entries)
                row["resource_entries"] = sum(isinstance(e, ResourceFileEntry) for e in entries)
                row["rpf_binary_entries"] = sum(isinstance(e, BinaryFileEntry) and e.name.lower().endswith(".rpf") for e in entries)
                row["rpf_resource_entries"] = sum(isinstance(e, ResourceFileEntry) and e.name.lower().endswith(".rpf") for e in entries)
                row["vehicle_resource_entries"] = sum(isinstance(e, ResourceFileEntry) and Path(e.name).suffix.lower() in {".yft",".ytd",".ydr",".ydd",".ybn"} for e in entries)

                # If the first TOC entry is not a directory, retry the same encrypted TOC
                # using plausible archive-name seeds. This tests the NG key-index input
                # without changing the source archive.
                if entries and not isinstance(entries[0], DirEntry):
                    candidates = list(dict.fromkeys([path.name, rel, rel.replace("\\", "/"), str(path)]))
                    for candidate in candidates:
                        try:
                            test = rpf.Archive(path, keys=keys, name=candidate)
                            try:
                                if test.all_entries and isinstance(test.all_entries[0], DirEntry):
                                    first = test.all_entries[0]
                                    row.update(candidate_name_used=candidate, candidate_root_class=type(first).__name__,
                                               candidate_root_name=first.name, candidate_root_h1=f"0x{first.field_h1:08X}",
                                               candidate_root_h2=f"0x{first.field_h2:08X}")
                                    break
                            finally:
                                mapped = getattr(test, "_data", None)
                                if isinstance(mapped, mmap.mmap):
                                    mapped.close()
                        except Exception:
                            pass

                    # Exhaustively test all 101 NG key slots against the root-entry
                    # signature. This separates a bad name/length seed from bad tables
                    # or a different TOC format without decrypting every TOC 101 times.
                    original_selector = crypto.get_ng_key_index
                    try:
                        data = arc._data
                        entries_start = 16
                        entries_end = entries_start + int(row["entry_count"]) * 16
                        names_end = entries_end + int(row["names_length"])
                        encrypted_entries = bytes(data[entries_start:entries_end])
                        encrypted_names = bytes(data[entries_end:names_end])
                        for key_index in range(101):
                            crypto.get_ng_key_index = lambda _name, _length, i=key_index: i
                            first = crypto.decrypt_ng(encrypted_entries[:16], keys, rel, size)
                            name_offset, ident, child_index, child_count = struct.unpack("<IIII", first)
                            if (ident == 0x7FFFFF00 and name_offset < int(row["names_length"])
                                    and child_index <= int(row["entry_count"])
                                    and child_count <= int(row["entry_count"])
                                    and child_index + child_count <= int(row["entry_count"])):
                                row["bruteforce_root_key_index"] = key_index
                                decoded_names = crypto.decrypt_ng(encrypted_names, keys, rel, size)
                                root_name = rpf._read_cstring(decoded_names, name_offset)
                                row["bruteforce_root_name"] = root_name
                                break
                    finally:
                        crypto.get_ng_key_index = original_selector
                print(f"[{index}/{len(set(targets))}] {rel}: {row['encryption_mode']}, root={row['first_entry_class']}, brute_key={row['bruteforce_root_key_index']}", flush=True)
            except Exception as exc:
                row["first_entry_class"] = "ERROR"
                row["diagnostic_error"] = repr(exc)
                print(f"[{index}/{len(set(targets))}] {rel}: ERROR {exc}", flush=True)
            finally:
                try:
                    data = getattr(locals().get("arc", None), "_data", None)
                    if isinstance(data, mmap.mmap): data.close()
                except Exception:
                    pass
            w.writerow(row)
    rpf.Archive._build_tree = original_build_tree
    print("Diagnostic CSV:", out)
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception:
        traceback.print_exc()
        raise
