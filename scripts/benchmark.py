#!/usr/bin/env python3
"""合法音节 benchmark：检查 decode_ascii 对所有词典合法音节的输出。

依赖：librime、terra_pinyin 词典（由 build.nu 的 `TERRA_DICT` 指定）。
"""

import argparse
import ctypes as C
import ctypes.util
import os
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SHARED = Path("/usr/share/rime-data")


class RimeTraits(C.Structure):
    _fields_ = [
        ("data_size", C.c_int),
        ("shared_data_dir", C.c_char_p),
        ("user_data_dir", C.c_char_p),
        ("distribution_name", C.c_char_p),
        ("distribution_code_name", C.c_char_p),
        ("distribution_version", C.c_char_p),
        ("app_name", C.c_char_p),
        ("log_dir", C.c_char_p),
        ("modules", C.c_void_p),
        ("min_log_level", C.c_int),
        ("log_level", C.c_int),
        ("enable_redirect_stdout", C.c_int),
    ]


class RimeComposition(C.Structure):
    _fields_ = [
        ("length", C.c_int),
        ("cursor_pos", C.c_int),
        ("sel_start", C.c_int),
        ("sel_end", C.c_int),
        ("preedit", C.c_char_p),
    ]


class RimeCandidate(C.Structure):
    _fields_ = [
        ("text", C.c_char_p),
        ("comment", C.c_char_p),
        ("reserved", C.c_void_p),
    ]


class RimeMenu(C.Structure):
    _fields_ = [
        ("page_size", C.c_int),
        ("page_no", C.c_int),
        ("is_last_page", C.c_int),
        ("highlighted_candidate_index", C.c_int),
        ("num_candidates", C.c_int),
        ("candidates", C.POINTER(RimeCandidate)),
        ("select_keys", C.c_char_p),
    ]


class RimeContext(C.Structure):
    _fields_ = [
        ("data_size", C.c_int),
        ("composition", RimeComposition),
        ("menu", RimeMenu),
        ("commit_text_preview", C.c_char_p),
        ("select_labels", C.POINTER(C.c_char_p)),
    ]


def load_librime():
    path = os.environ.get("RIME_LIB")
    if not path:
        for candidate in (
            "/usr/lib/x86_64-linux-gnu/librime.so.1.7.3",
            "/usr/lib/x86_64-linux-gnu/librime.so.1",
        ):
            if os.path.exists(candidate):
                path = candidate
                break
    if not path:
        path = ctypes.util.find_library("rime")
    if not path:
        raise RuntimeError("cannot find librime; set RIME_LIB")
    lib = C.CDLL(path)
    lib.RimeSetup.argtypes = [C.POINTER(RimeTraits)]
    lib.RimeInitialize.argtypes = [C.POINTER(RimeTraits)]
    lib.RimeStartMaintenance.argtypes = [C.c_int]
    lib.RimeSelectSchema.argtypes = [C.c_size_t, C.c_char_p]
    lib.RimeSelectSchema.restype = C.c_int
    lib.RimeCreateSession.restype = C.c_size_t
    lib.RimeProcessKey.argtypes = [C.c_size_t, C.c_int, C.c_int]
    lib.RimeProcessKey.restype = C.c_int
    lib.RimeGetContext.argtypes = [C.c_size_t, C.POINTER(RimeContext)]
    lib.RimeGetContext.restype = C.c_int
    lib.RimeFreeContext.argtypes = [C.POINTER(RimeContext)]
    lib.RimeClearComposition.argtypes = [C.c_size_t]
    lib.RimeDestroySession.argtypes = [C.c_size_t]
    lib.RimeFinalize.argtypes = []
    lib.RimeJoinMaintenanceThread.argtypes = []
    return lib


def parse_algebra(schema_path):
    with open(schema_path, encoding="utf-8") as f:
        schema = yaml.safe_load(f)
    rules = []
    for raw in schema["speller"]["algebra"]:
        if raw.startswith(("abbrev/", "derive/")):
            continue
        if raw.startswith("xform/"):
            m = re.match(r"^xform/(.*)/(.*)/$", raw)
            if not m:
                raise ValueError(f"bad xform rule: {raw}")
            pat, rep = m.group(1), m.group(2)
            # Rime xform replacement uses $1 etc.
            rep = re.sub(r"\$(\d+)", r"\\g<\1>", rep)
            rules.append(("xform", pat, rep))
        elif raw.startswith("xlit/"):
            m = re.match(r"^xlit/(.*)/(.*)/$", raw)
            if not m:
                raise ValueError(f"bad xlit rule: {raw}")
            left, right = m.group(1), m.group(2)
            if len(left) != len(right):
                raise ValueError(f"xlit length mismatch: {raw}")
            rules.append(("xlit", dict(zip(left, right))))
    return rules


def encode(syllable, rules):
    s = syllable
    for kind, *args in rules:
        if kind == "xform":
            s = re.sub(args[0], args[1], s)
        else:
            s = "".join(args[0].get(ch, ch) for ch in s)
    return s


def normalize_expected(syllable):
    s = syllable.replace("ü", "v")
    if s == "r5":
        s = "er5"
    m = re.fullmatch(r"wong([0-5])", s)
    if m:
        s = "weng" + m.group(1)
    return s


def load_syllables(dict_path):
    sylls = set()
    started = False
    with open(dict_path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == "...":
                started = True
                continue
            if not started or line.startswith("#") or "\t" not in line:
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2:
                continue
            for tok in parts[1].split():
                if re.fullmatch(r"[a-z]+[0-5]", tok):
                    sylls.add(tok)
    return sorted(sylls)


def build_user_dir(shared_data):
    tmp = tempfile.TemporaryDirectory(prefix="zhupin-bench-")
    user_dir = Path(tmp.name)
    for name in ("zhupin.schema.yaml", "zhupin_toneless.schema.yaml", "zhupin_preedit.yaml"):
        shutil.copy2(ROOT / name, user_dir / name)
    (user_dir / "default.custom.yaml").write_text(
        "patch:\n  schema_list:\n  - schema: zhupin\n  - schema: zhupin_toneless\n",
        encoding="utf-8",
    )
    (user_dir / "zhupin.custom.yaml").write_text(
        "patch:\n  translator/preedit_format:\n    __patch:\n"
        "      - zhupin_preedit:/decode_ascii\n",
        encoding="utf-8",
    )
    return tmp, user_dir


def collect_preedit(user_dir, shared_data, schema, codes):
    lib = load_librime()
    traits = RimeTraits()
    traits.data_size = C.sizeof(RimeTraits)
    traits.shared_data_dir = str(shared_data).encode()
    traits.user_data_dir = str(user_dir).encode()
    traits.distribution_name = b"Rime"
    traits.distribution_code_name = b"rime"
    traits.distribution_version = b"1.7.3"
    traits.app_name = b"zhupin_benchmark"
    traits.min_log_level = 0
    traits.log_level = 0
    lib.RimeSetup(C.byref(traits))
    lib.RimeInitialize(C.byref(traits))
    lib.RimeStartMaintenance(1)
    lib.RimeJoinMaintenanceThread()
    sid = lib.RimeCreateSession()
    if not lib.RimeSelectSchema(sid, schema.encode()):
        lib.RimeDestroySession(sid)
        lib.RimeFinalize()
        raise RuntimeError(f"cannot select schema {schema}")

    out = {}
    for code in codes:
        lib.RimeClearComposition(sid)
        for ch in code:
            lib.RimeProcessKey(sid, ord(ch), 0)
        ctx = RimeContext()
        ctx.data_size = C.sizeof(RimeContext)
        if lib.RimeGetContext(sid, C.byref(ctx)):
            preedit = ctx.composition.preedit.decode() if ctx.composition.preedit else ""
            out[code] = (preedit, ctx.menu.num_candidates)
            lib.RimeFreeContext(C.byref(ctx))
        else:
            out[code] = (None, 0)
    lib.RimeDestroySession(sid)
    lib.RimeFinalize()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--shared-data", type=Path, default=DEFAULT_SHARED)
    ap.add_argument("--schema", default="zhupin")
    ap.add_argument("--dict", type=Path, required=True)
    args = ap.parse_args()

    dict_path = args.dict if args.dict.is_absolute() else ROOT / args.dict
    syllables = load_syllables(dict_path)
    rules = parse_algebra(ROOT / "zhupin.schema.yaml")

    expected = defaultdict(set)
    for syll in syllables:
        code = encode(syll, rules)
        if not code:
            continue
        expected[code].add(normalize_expected(syll))
        if code[-1] in "qrzsl":
            expected[code[:-1]].add(normalize_expected(syll)[:-1])

    tmp, user_dir = build_user_dir(args.shared_data)
    try:
        got = collect_preedit(user_dir, args.shared_data, args.schema, sorted(expected))
    finally:
        tmp.cleanup()

    checked = 0
    segmented = []
    diffs = []
    for code, vals in sorted(expected.items()):
        preedit, ncand = got.get(code, (None, 0))
        if not ncand:
            continue
        checked += 1
        if preedit in vals:
            continue
        if preedit and " " in preedit:
            # Rime 按普通音节切开了；没有对应单音节字时是正常行为。
            segmented.append((code, sorted(vals), preedit))
        else:
            diffs.append((code, sorted(vals), preedit))

    # eh 同时对应 ê（ㄝ）和零声母 eng（ㄥ），是 README 记录的已知重合。
    known = [d for d in diffs if d[0] == "ehl"]
    unexpected = [d for d in diffs if d[0] != "ehl"]

    print(
        f"syllables: {len(syllables)}  codes: {len(expected)}  checked: {checked}  "
        f"segmented: {len(segmented)}  known: {len(known)}  unexpected: {len(unexpected)}"
    )
    for code, vals, out in segmented:
        print(f"  segmented (normal): {code}: expected {vals}, got {out!r}")
    for code, vals, out in known:
        print(f"  known (eh overlap): {code}: expected {vals}, got {out!r}")
    for code, vals, out in unexpected:
        print(f"  UNEXPECTED: {code}: expected {vals}, got {out!r}")
    return 1 if unexpected else 0


if __name__ == "__main__":
    sys.exit(main())
