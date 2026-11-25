#!/usr/bin/env python3
"""Inspect DOBE ls.dat and normalize explicitly selected, known-profile Lua chunks.

Does not run Lua or the compiler. An optional caller-selected LuaDec only parses
the normalized chunk. Results, diagnostics and cache receipts stay in --out-root.
"""
import argparse
import fnmatch
import hashlib
import json
import struct
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1"
COMPILER_SHA256 = "925745f19f208a09b8f08c3bb590a262a79b32a5fcb498255a36182c49137edb"
KEY_OFFSET = 0x516C0
MAX_MEMBER_BYTES = 64 * 1024 * 1024
HEADER = b"\x1bLuaQ\x00\x01\x04\x04\x04\x08\x00"
CUSTOM = ("NOTUSED0 NOTUSED1 NOTUSED2 NOTUSED3 NOTUSED4 NOTUSED5 NOTUSED6 "
          "CLOSURE CLOSE SETLIST TFORLOOP FORPREP FORLOOP RETURN NEWTABLE SELF "
          "ADD SUB MUL DIV MOD POW UNM NOT SETTABLE SETUPVAL SETGLOBAL GETTABLE "
          "GETGLOBAL GETUPVAL LOADNIL LOADBOOL LOADK MOVE LEN CONCAT JMP EQ LT "
          "LE TEST TESTSET CALL TAILCALL VARARG").split()
STANDARD = ("MOVE LOADK LOADBOOL LOADNIL GETUPVAL GETGLOBAL GETTABLE SETGLOBAL "
            "SETUPVAL SETTABLE NEWTABLE SELF ADD SUB MUL DIV MOD POW UNM NOT "
            "LEN CONCAT JMP EQ LT LE TEST TESTSET CALL TAILCALL RETURN FORLOOP "
            "FORPREP TFORLOOP SETLIST CLOSE CLOSURE VARARG").split()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    with Path(path).open("rb") as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
        return h.hexdigest()


def unmask_outer(raw, member):
    if len(raw) < 12 or raw[0] != 1:
        raise ValueError("Not the validated DOBE encrypted Lua profile")
    state = sum(member[-11:].encode("utf-8")) * 16807 % 2147483647
    mask = (state + 1) & 255
    if mask != raw[1] ^ ord("L"):
        raise ValueError("Member name/outer mask mismatch; do not guess a profile")
    end = (len(raw) - 2) // 16 * 16 + 1
    period = max(len(raw) // 10, 123)
    result = bytearray(raw)
    result[0] = 27
    for start in range(1, end, 16):
        if start % period == 100:
            state = state * 16807 % 2147483647
            mask = (state + 1) & 255
        for offset in range(start, start + 16):
            result[offset] ^= mask
    return bytes(result)


class ChunkReader:
    def __init__(self, data, key, size_t=8):
        if data[:12] != HEADER:
            raise ValueError("Unsupported Lua header after outer decoding")
        self.data, self.key, self.size_t = data, key, size_t
        self.pos, self.masked, self.functions = 12, False, 0
        self.out = bytearray(HEADER)
        self.out[8] = size_t

    def take(self, count):
        if count < 0 or count > len(self.data) - self.pos:
            raise ValueError(f"Truncated chunk at {self.pos}, requested {count} bytes")
        value = self.data[self.pos:self.pos + count]
        self.pos += count
        if self.masked and count < 32:
            value = bytes(x ^ self.key[i] if x not in (0, self.key[i]) else x
                          for i, x in enumerate(value))
        return value

    def integer(self):
        value = self.take(4)
        self.out.extend(value)
        return struct.unpack("<I", value)[0]

    def string(self):
        length = struct.unpack("<I", self.take(4))[0]
        self.out.extend(struct.pack("<Q" if self.size_t == 8 else "<I", length))
        value = self.take(length)
        if length and value[-1] != 0:
            raise ValueError(f"Unterminated Lua string at {self.pos - length}")
        self.out.extend(value)

    def function(self, depth=0):
        self.functions += 1
        if depth > 150 or self.functions > 100000:
            raise ValueError("Function nesting/count exceeds this decoder's resource limit")
        # The original dumper shares a flag across recursion, not a per-frame flag.
        self.string()
        self.integer()
        self.integer()
        for _ in range(4):
            self.out.extend(self.take(1))
        self.masked = True
        count = self.integer()
        code = self.take(count * 4)
        extra = False
        for index in range(count):
            instruction = struct.unpack_from("<I", code, index * 4)[0]
            if extra:  # SETLIST's following raw word is data, not an opcode.
                extra = False
            else:
                opcode = instruction & 63
                if opcode >= len(CUSTOM) or CUSTOM[opcode] not in STANDARD:
                    raise ValueError(f"Unsupported opcode {opcode} in function {self.functions}")
                name = CUSTOM[opcode]
                extra = name == "SETLIST" and (instruction >> 14) & 511 == 0
                instruction = (instruction & ~63) | STANDARD.index(name)
            self.out.extend(struct.pack("<I", instruction))
        if extra:
            raise ValueError("SETLIST is missing its extra data word")
        for _ in range(self.integer()):
            kind = self.take(1)[0]
            self.out.append(kind)
            if kind == 4:
                self.string()
            elif kind == 3:
                self.out.extend(self.take(8))
            elif kind == 1:
                value = self.take(1)
                if value not in (b"\x00", b"\x01"):
                    raise ValueError("Invalid boolean constant")
                self.out.extend(value)
            elif kind != 0:
                raise ValueError(f"Unsupported constant type {kind} at {self.pos}")
        for _ in range(self.integer()):
            self.function(depth + 1)
        self.out.extend(self.take(self.integer() * 4))
        for _ in range(self.integer()):
            self.string()
            self.integer()
            self.integer()
        for _ in range(self.integer()):
            self.string()
        self.masked = False

    def normalize(self):
        self.function()
        if self.pos != len(self.data):
            raise ValueError(f"Unconsumed bytes: {len(self.data) - self.pos}")
        return bytes(self.out)


def normalize(raw, member, compiler_bytes, size_t=8):
    if digest(compiler_bytes) != COMPILER_SHA256:
        raise ValueError("Unknown compiler fingerprint: revalidate the format before decoding")
    key = struct.unpack_from("<64I", compiler_bytes, KEY_OFFSET)
    if any(value > 255 for value in key):
        raise ValueError("Invalid short-block mask table")
    reader = ChunkReader(unmask_outer(raw, member), key, size_t)
    return reader.normalize(), reader.functions


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_luadec(tool, target, folder, timeout):
    runs = []
    for name, flags in (("decompiled", []), ("disassembly", ["-dis"])):
        command = [str(tool), *flags, "-se", "UTF8", str(target)]
        try:
            result = subprocess.run(command, capture_output=True, timeout=timeout, cwd=folder)
            stdout, stderr, code = result.stdout, result.stderr, result.returncode
        except subprocess.TimeoutExpired as exc:
            stdout, stderr, code = exc.stdout or b"", exc.stderr or b"", None
        output = name + (".lua" if name == "decompiled" else ".txt")
        (folder / output).write_bytes(stdout)
        (folder / (name + ".stderr.txt")).write_bytes(stderr)
        warning = bool(stderr.strip()) or b"DECOMPILER ERROR" in stdout
        status = "timeout" if code is None else (
            "failed" if code != 0 or not stdout.strip() else "warnings" if warning else "ok")
        runs.append({"operation": name, "status": status, "exit_code": code,
                     "command": command, "output": output})
    return runs


def decode_member(args, archive, package_sha, compiler_bytes, member, tool_sha):
    matches = [i for i in archive.infolist() if i.filename == member]
    if len(matches) != 1 or matches[0].is_dir():
        raise ValueError(f"Expected one exact regular member: {member}")
    info = matches[0]
    if not 12 <= info.file_size <= MAX_MEMBER_BYTES:
        raise ValueError(f"Member size outside supported bounds: {info.file_size}")
    raw = archive.read(info)  # zipfile verifies CRC; no archive paths are extracted.
    identity = {"package_sha256": package_sha, "member": member,
                "member_sha256": digest(raw), "compiler_sha256": COMPILER_SHA256,
                "decoder_sha256": file_digest(__file__), "size_t": args.size_t,
                "luadec_sha256": tool_sha, "timeout_seconds": args.timeout}
    cache_key = digest(json.dumps(identity, sort_keys=True).encode())
    folder = args.out_root.resolve() / cache_key
    if args.dry_run:
        return {"status": "planned", "identity": identity, "directory": str(folder)}
    if folder.exists():
        receipt = folder / "evidence.json"
        if not receipt.is_file():
            raise ValueError(f"Incomplete existing result; preserve it and choose another out-root: {folder}")
        evidence = json.loads(receipt.read_text(encoding="utf-8"))
        if evidence["identity"] != identity:
            raise ValueError("Cache identity mismatch")
        for name, expected in evidence["outputs"].items():
            if Path(name).name != name or file_digest(folder / name) != expected:
                raise ValueError(f"Cache artifact changed: {name}")
        return {"status": "cached", "directory": str(folder), "evidence": str(receipt),
                "analysis": evidence["analysis"]}
    normalized, functions = normalize(raw, member, compiler_bytes, args.size_t)
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "input.ls").write_bytes(raw)
    target = folder / "standard.luac"
    target.write_bytes(normalized)
    analysis = run_luadec(args.luadec, target, folder, args.timeout) if args.luadec else []
    evidence = {"identity": identity, "decoder_version": VERSION,
                "created_utc": datetime.now(timezone.utc).isoformat(),
                "package": str(args.package.resolve()), "compiler": str(args.compiler.resolve()),
                "member_crc32": f"{info.CRC:08x}", "functions": functions,
                "all_input_bytes_consumed": True, "analysis": analysis,
                "limitations": ["Reconstructed Lua is not original source or observed execution.",
                                "Check decompiler warnings and verify important branches in disassembly.",
                                "This decoder accepts only the fingerprinted DOBE Lua 5.1 profile."],
                "outputs": {p.name: file_digest(p) for p in folder.iterdir() if p.is_file()}}
    save_json(folder / "evidence.json", evidence)
    return {"status": "decoded", "directory": str(folder),
            "evidence": str(folder / "evidence.json"), "analysis": analysis}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="List matching names only; no extraction")
    listing.add_argument("--package", type=Path, required=True)
    listing.add_argument("--match", default="*", help="Case-insensitive filename glob")
    decoding = commands.add_parser("decode", help="Normalize exact members; optionally invoke LuaDec")
    decoding.add_argument("--package", type=Path, required=True)
    decoding.add_argument("--member", action="append", required=True)
    decoding.add_argument("--compiler", type=Path, required=True, help="Existing luac_v2.exe; read, never execute")
    decoding.add_argument("--out-root", type=Path, required=True, help="Evidence/cache directory outside the project")
    decoding.add_argument("--luadec", type=Path)
    decoding.add_argument("--size-t", type=int, choices=(4, 8), default=8)
    decoding.add_argument("--timeout", type=int, default=90)
    decoding.add_argument("--dry-run", action="store_true", help="Inspect inputs and output identities without writes")
    args = parser.parse_args(argv)
    package_sha = file_digest(args.package)
    with zipfile.ZipFile(args.package) as archive:
        if args.command == "list":
            names = [{"name": i.filename, "bytes": i.file_size} for i in archive.infolist()
                     if not i.is_dir() and fnmatch.fnmatchcase(i.filename.lower(), args.match.lower())]
            result = {"package_sha256": package_sha, "total_entries": len(archive.infolist()),
                      "matches": names}
        else:
            source_dir, destination = args.package.resolve().parent, args.out_root.resolve()
            if destination == source_dir or source_dir in destination.parents:
                raise ValueError("Output must be outside the input package directory")
            if args.timeout <= 0:
                raise ValueError("Timeout must be positive")
            compiler_bytes = args.compiler.read_bytes()
            if digest(compiler_bytes) != COMPILER_SHA256:
                raise ValueError("Unknown compiler fingerprint; do not apply this profile")
            if args.luadec:
                args.luadec = args.luadec.resolve(strict=True)
            tool_sha = file_digest(args.luadec) if args.luadec else None
            result = {"results": [decode_member(args, archive, package_sha, compiler_bytes, n, tool_sha)
                                  for n in dict.fromkeys(args.member)]}
    if file_digest(args.package) != package_sha:
        raise ValueError("Input package changed during analysis; results need a fresh snapshot")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, struct.error) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
