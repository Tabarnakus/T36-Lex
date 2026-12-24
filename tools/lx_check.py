#!/usr/bin/env python3
"""Form check for LX/0.2 records (T36-Lex spec, section 3).

Checks form only: field count and types, version, id, scope, act, state,
refs and the per-act table. It does not check meaning, truth or authority.

Usage:
  python3 tools/lx_check.py FILE.jsonl                  # report each line
  python3 tools/lx_check.py --expect valid FILE.jsonl   # exit 1 if any line is rejected
  python3 tools/lx_check.py --expect invalid FILE.jsonl # exit 1 if any line is accepted
"""
import json
import re
import sys

ACTS = {
    # act: (allowed basis, allowed phases, ref rule)
    "OBS": ({"V", "R"}, {"-"}, "SRC+REC"),
    "CLAIM": ({"V", "R", "H", "U"}, {"-"}, "SRC|REC|MSG if V/R"),
    "OUT": ({"V", "R"}, {"PASS", "PARTIAL", "FAIL", "NOT_ASSESSABLE"}, "REC"),
    "ASK": ({"-"}, {"OPEN"}, "optional"),
    "PROP": ({"-"}, {"DRAFT"}, "optional"),
    "STOP": ({"V", "R", "U"}, {"BLOCKED"}, "optional"),
    "GOREF": ({"V", "R"}, {"REF_ONLY"}, "AUTH"),
    "ACK": ({"V", "R"}, {"RECEIVED"}, "MSG"),
    "DIF": ({"V", "R", "H", "U"}, {"OPEN"}, "2 distinct SRC/REC/MSG"),
    "REV": ({"V", "R"}, {"SUPERSEDES"}, "PREV+SRC"),
}
REF_TYPES = {"SRC", "REC", "MSG", "AUTH", "PREV"}
ID_RE = re.compile(r"^[^:\s]+:[^:\s]+$")
SCOPE_RE = re.compile(r"^[^@\s]+@[^@\s]+$")


def check(rec):
    """Return None if the record passes the form check, else a reason."""
    if not isinstance(rec, list) or len(rec) != 7:
        return "not a JSON array of exactly 7 fields"
    version, rid, scope, act, state, refs, body = rec
    if version != "LX/0.2":
        return "version is not exactly LX/0.2"
    if not isinstance(rid, str) or not ID_RE.match(rid):
        return "id is not namespace:identifier"
    if not isinstance(scope, str) or not SCOPE_RE.match(scope):
        return "scope is not object@version with exactly one @ and no spaces"
    if not isinstance(act, str):
        return "act is not a string"
    if act not in ACTS:
        return "act is not one of the 10 acts (exact case)"
    if (not isinstance(state, list) or len(state) != 2
            or not all(isinstance(s, str) for s in state)):
        return "state is not [basis, phase]"
    basis, phase = state
    allowed_basis, allowed_phase, rule = ACTS[act]
    if basis not in allowed_basis:
        return f"basis {basis!r} not allowed for {act}"
    if phase not in allowed_phase:
        return f"phase {phase!r} not allowed for {act}"
    if not isinstance(refs, list):
        return "refs is not a list"
    pairs = []
    for ref in refs:
        if (not isinstance(ref, list) or len(ref) != 2
                or not all(isinstance(x, str) for x in ref)):
            return "a ref is not a [type, locator] pair of strings"
        rtype, loc = ref
        if rtype not in REF_TYPES:
            return f"ref type {rtype!r} is not SRC, REC, MSG, AUTH or PREV"
        if not loc or loc != loc.strip():
            return "a ref locator is empty or has leading or trailing spaces"
        pairs.append((rtype, loc))
    types = {t for t, _ in pairs}
    if rule == "SRC+REC" and not {"SRC", "REC"} <= types:
        return f"{act} needs SRC and REC"
    if rule == "REC" and "REC" not in types:
        return f"{act} needs REC"
    if rule == "AUTH" and "AUTH" not in types:
        return f"{act} needs AUTH"
    if rule == "MSG" and "MSG" not in types:
        return f"{act} needs MSG"
    if rule == "PREV+SRC" and not {"PREV", "SRC"} <= types:
        return f"{act} needs PREV and SRC"
    if rule.startswith("SRC|REC|MSG") and basis in {"V", "R"} and not types & {"SRC", "REC", "MSG"}:
        return "CLAIM with basis V or R needs SRC, REC or MSG"
    if rule.startswith("2 distinct"):
        locs = {loc for t, loc in pairs if t in {"SRC", "REC", "MSG"}}
        if len(locs) < 2:
            return "DIF needs at least 2 different SRC, REC or MSG locators"
    if not isinstance(body, str):
        return "body is not a string"
    return None


def main(argv):
    expect = None
    if len(argv) >= 2 and argv[0] == "--expect":
        expect, argv = argv[1], argv[2:]
    if len(argv) != 1 or expect not in (None, "valid", "invalid"):
        print(__doc__)
        return 2
    seen = {}
    failures = 0
    with open(argv[0], encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.rstrip("\n")
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
                reason = check(rec)
            except json.JSONDecodeError as exc:
                rec, reason = None, f"not valid JSON ({exc.msg})"
            if reason is None:
                prev = seen.get(rec[1])
                if prev is not None and prev != rec:
                    print(f"line {n}: NOTE same id as an earlier record with different values: DIF + STOP")
                elif prev is not None:
                    print(f"line {n}: NOTE duplicate of an earlier record: do not repeat the effect")
                seen.setdefault(rec[1], rec)
            status = "OK" if reason is None else f"REJECT: {reason}"
            print(f"line {n}: {status}")
            if (expect == "valid" and reason is not None) or (expect == "invalid" and reason is None):
                failures += 1
    if expect:
        print(f"{failures} line(s) not as expected" if failures else f"all lines {expect} as expected")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
