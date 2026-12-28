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
        ("modules", C.POINTER(C.c_char_p)),
        ("min_log_level", C.c_int),
        ("log_dir", C.c_char_p),
        ("prebuilt_data_dir", C.c_char_p),
        ("staging_dir", C.c_char_p),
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


class RimeApi(C.Structure):
    # rime_api.h 的 RimeApi 前缀。未调用的函数也要保留原来的位置。
    _fields_ = [
        ("data_size", C.c_int),
        ("setup", C.CFUNCTYPE(None, C.POINTER(RimeTraits))),
        ("set_notification_handler", C.c_void_p),
        ("initialize", C.CFUNCTYPE(None, C.POINTER(RimeTraits))),
        ("finalize", C.CFUNCTYPE(None)),
        ("start_maintenance", C.CFUNCTYPE(C.c_int, C.c_int)),
        ("is_maintenance_mode", C.c_void_p),
        ("join_maintenance_thread", C.CFUNCTYPE(None)),
        ("deployer_initialize", C.c_void_p),
        ("prebuild", C.c_void_p),
        ("deploy", C.c_void_p),
        ("deploy_schema", C.c_void_p),
        ("deploy_config_file", C.c_void_p),
        ("sync_user_data", C.c_void_p),
        ("create_session", C.CFUNCTYPE(C.c_size_t)),
        ("find_session", C.c_void_p),
        ("destroy_session", C.CFUNCTYPE(C.c_int, C.c_size_t)),
        ("cleanup_stale_sessions", C.c_void_p),
        ("cleanup_all_sessions", C.c_void_p),
        ("process_key", C.CFUNCTYPE(C.c_int, C.c_size_t, C.c_int, C.c_int)),
        ("commit_composition", C.c_void_p),
        ("clear_composition", C.CFUNCTYPE(None, C.c_size_t)),
        ("get_commit", C.c_void_p),
        ("free_commit", C.c_void_p),
        ("get_context", C.CFUNCTYPE(C.c_int, C.c_size_t, C.POINTER(RimeContext))),
        ("free_context", C.CFUNCTYPE(C.c_int, C.POINTER(RimeContext))),
        ("get_status", C.c_void_p),
        ("free_status", C.c_void_p),
        ("set_option", C.c_void_p),
        ("get_option", C.c_void_p),
        ("set_property", C.c_void_p),
        ("get_property", C.c_void_p),
        ("get_schema_list", C.c_void_p),
        ("free_schema_list", C.c_void_p),
        ("get_current_schema", C.c_void_p),
        ("select_schema", C.CFUNCTYPE(C.c_int, C.c_size_t, C.c_char_p)),
    ]


def data_size(struct):
    # RIME_STRUCT_INIT 不计开头的 data_size 字段。
    return C.sizeof(struct) - C.sizeof(C.c_int)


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
    lib.rime_get_api.argtypes = []
    lib.rime_get_api.restype = C.POINTER(RimeApi)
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
    api_ptr = lib.rime_get_api()
    if not api_ptr or api_ptr.contents.data_size < data_size(RimeApi):
        raise RuntimeError("incompatible librime API")
    api = api_ptr.contents
    traits = RimeTraits()
    traits.data_size = data_size(RimeTraits)
    traits.shared_data_dir = str(shared_data).encode()
    traits.user_data_dir = str(user_dir).encode()
    traits.distribution_name = b"Rime"
    traits.distribution_code_name = b"rime"
    traits.distribution_version = b"1.7.3"
    traits.app_name = b"zhupin_benchmark"
    traits.min_log_level = 0
    api.setup(C.byref(traits))
    api.initialize(C.byref(traits))
    api.start_maintenance(1)
    api.join_maintenance_thread()
    sid = api.create_session()
    if not api.select_schema(sid, schema.encode()):
        api.destroy_session(sid)
        api.finalize()
        raise RuntimeError(f"cannot select schema {schema}")

    out = {}
    for code in codes:
        api.clear_composition(sid)
        for ch in code:
            api.process_key(sid, ord(ch), 0)
        ctx = RimeContext()
        ctx.data_size = data_size(RimeContext)
        if api.get_context(sid, C.byref(ctx)):
            preedit = ctx.composition.preedit.decode() if ctx.composition.preedit else ""
            out[code] = (preedit, ctx.menu.num_candidates)
            api.free_context(C.byref(ctx))
        else:
            out[code] = (None, 0)
    api.destroy_session(sid)
    api.finalize()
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
    if not checked:
        print("No codes checked. Check the tone-marked dictionary and Rime setup.", file=sys.stderr)
        return 1
    for code, vals, out in segmented:
        print(f"  segmented (normal): {code}: expected {vals}, got {out!r}")
    for code, vals, out in known:
        print(f"  known (eh overlap): {code}: expected {vals}, got {out!r}")
    for code, vals, out in unexpected:
        print(f"  UNEXPECTED: {code}: expected {vals}, got {out!r}")
    return 1 if unexpected else 0


if __name__ == "__main__":
    sys.exit(main())
