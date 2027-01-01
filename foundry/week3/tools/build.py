"""Build the Week 3 queue (DRAFT) from bank.py: posted statements, starter stubs,
box-only hidden tests and reference files; then check every reference passes
its hidden tests and every empty stub misses. Usage: python3 tools/build.py"""
import copy, inspect, json, os, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import bank  # noqa: E402

DAYS = {1: "strings mastery, part 1", 2: "strings mastery, part 2", 3: "lists mastery",
        4: "loops in depth", 5: "two pointers, a first look",
        6: "API responses: extract", 7: "API responses: transform"}


def norm(v):
    return json.loads(json.dumps(v))


def call(p, args):
    try:
        return norm(p["ref"](*copy.deepcopy(list(args))))
    except ValueError:
        return bank.RAISES


def show(p, args, want):
    a = ", ".join(repr(x) for x in args)
    w = "raises ValueError" if want == bank.RAISES else "returns " + repr(want)
    return "`%s(%s)` %s" % (p["fn"], a, w)


def main():
    for d in ("problems", "hidden", "starter", "reference", "scratch"):
        os.makedirs(os.path.join(HERE, d), exist_ok=True)
    bad = 0
    blocks = {}
    for p in bank.P:
        cases = []
        for args, want in p["examples"]:
            got = call(p, args)
            if got != norm(want):
                bad += 1
                print("EXAMPLE MISMATCH", p["id"], args, "want", want, "got", got)
            cases.append({"args": norm(list(args)), "want": norm(want)})
        for args in p["hidden"]:
            cases.append({"args": norm(list(args)), "want": call(p, args)})
        seen = set()
        for c in cases:
            k = json.dumps(c["args"], sort_keys=True)
            if k in seen:
                bad += 1
                print("DUPLICATE CASE", p["id"], k[:80])
            seen.add(k)
        if len(cases) < 8:
            bad += 1
            print("TOO FEW CASES", p["id"], len(cases))
        with open(os.path.join(HERE, "hidden", p["id"] + ".json"), "w") as fh:
            json.dump({"id": p["id"], "fn": p["fn"], "bar_min": p["bar"], "cases": cases}, fh, sort_keys=True)
            fh.write("\n")
        sig = str(inspect.signature(p["ref"]))
        low = p["id"].lower().replace("-", "_")
        with open(os.path.join(HERE, "starter", low + ".py"), "w") as fh:
            fh.write("# %s %s (time bar %d min). Unaided: no AI, no autocomplete.\n\n\ndef %s%s:\n    pass\n" % (
                p["id"], p["title"], p["bar"], p["fn"], sig))
        with open(os.path.join(HERE, "reference", low + ".py"), "w") as fh:
            fh.write("# %s reference (BOX ONLY, not for the trainee before the rep)\nimport json\n\n\n%s" % (
                p["id"], inspect.getsource(p["ref"])))
        ex = "\n".join("• " + show(p, a, w) for a, w in p["examples"])
        blocks.setdefault(p["day"], []).append("*%s  %s*  (tags: %s; time bar %d min; %d graded cases)\n%s\n%s" % (
            p["id"], p["title"], ", ".join(p["tags"]), p["bar"], len(cases), p["text"], ex))
    msgs = {}
    for d in DAYS:
        if len(blocks.get(d, [])) != 3:
            bad += 1
            print("SESSION", d, "does not hold 3 problems")
        bars = sum(p["bar"] for p in bank.P if p["day"] == d)
        msgs[d] = "*WEEK 3 DRAFT, session %d of 7: %s* (3 problems, %d min of time bars)\n\n" % (
            d, DAYS[d], bars) + "\n\n".join(blocks.get(d, []))
        n = len(msgs[d])
        if n >= 3900 or any(c in msgs[d] for c in "<>&"):
            bad += 1
            print("SESSION MESSAGE FAULT", d, n)
        print("session %d message %d chars, bars %d min" % (d, n, bars))
    json.dump(msgs, open(os.path.join(HERE, "scratch", "blocks.json"), "w"), indent=1)
    with open(os.path.join(HERE, "problems", "WEEK3_QUEUE_DRAFT.md"), "w") as fh:
        fh.write("\n\n".join(msgs[d] for d in DAYS) + "\n")
    with open(os.path.join(HERE, "tags.json"), "w") as fh:
        json.dump(dict((p["id"], p["tags"]) for p in bank.P), fh, indent=1)
        fh.write("\n")
    grade = os.path.join(HERE, "tools", "grade.py")
    tot = refs = stubs = 0
    for p in bank.P:
        low = p["id"].lower().replace("-", "_")
        r = subprocess.run([sys.executable, grade, p["id"], os.path.join(HERE, "reference", low + ".py")], capture_output=True, text=True)
        s = subprocess.run([sys.executable, grade, p["id"], os.path.join(HERE, "starter", low + ".py")], capture_output=True, text=True)
        n = len(json.load(open(os.path.join(HERE, "hidden", p["id"] + ".json")))["cases"])
        tot += n
        okr = r.returncode == 0 and r.stdout.rstrip().endswith("PASS")
        oks = s.returncode == 1 and "MISS" in s.stdout
        refs += okr
        stubs += oks
        if not (okr and oks):
            bad += 1
        print("%s s%d %-28s bar %2d min cases %2d  reference %s (exit %d)  empty stub %s (exit %d)  %s" % (
            p["id"], p["day"], ",".join(p["tags"]), p["bar"], n, "PASS" if okr else "BAD", r.returncode,
            "MISS" if oks else "BAD", s.returncode, p["title"]))
    print("references PASS %d of %d; empty stubs MISS %d of %d" % (refs, len(bank.P), stubs, len(bank.P)))
    print("problems %d, hidden cases %d, time bars total %d min, faults %d" % (
        len(bank.P), tot, sum(p["bar"] for p in bank.P), bad))
    ok = not bad and len(bank.P) == 21
    print("BUILD: PASS" if ok else "BUILD: FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
