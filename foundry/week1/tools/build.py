"""Build the Week 1 queue from bank.py: posted statements, starter stubs,
box-only hidden tests and reference files; then check every reference passes
its hidden tests and every empty stub misses. Usage: python3 tools/build.py"""
import inspect, json, os, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import bank  # noqa: E402

DAYS = {1: "dicts and sets", 2: "strings", 3: "aggregation", 4: "JSON", 5: "sets and intervals",
        6: "records and logs", 7: "mixed"}


def norm(v):
    return json.loads(json.dumps(v))


def call(p, args):
    import copy
    try:
        return norm(p["ref"](*copy.deepcopy(list(args))))
    except ValueError:
        return bank.RAISES


def show(p, args, want):
    a = ", ".join(repr(x) for x in args)
    w = "raises ValueError" if want == bank.RAISES else "returns " + repr(want)
    return "`%s(%s)` %s" % (p["fn"], a, w)


def main():
    for d in ("problems", "hidden", "starter", "reference"):
        os.makedirs(os.path.join(HERE, d), exist_ok=True)
    bad = 0
    blocks = []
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
                print("DUPLICATE CASE", p["id"], k)
            seen.add(k)
        with open(os.path.join(HERE, "hidden", p["id"] + ".json"), "w") as fh:
            json.dump({"id": p["id"], "fn": p["fn"], "bar_min": p["bar"], "cases": cases}, fh, indent=1, sort_keys=True)
            fh.write("\n")
        sig = str(inspect.signature(p["ref"]))
        low = p["id"].lower().replace("-", "_")
        with open(os.path.join(HERE, "starter", low + ".py"), "w") as fh:
            fh.write("# %s %s (time bar %d min). Unaided: no AI, no autocomplete.\n\n\ndef %s%s:\n    pass\n" % (
                p["id"], p["title"], p["bar"], p["fn"], sig))
        with open(os.path.join(HERE, "reference", low + ".py"), "w") as fh:
            fh.write("# %s reference (BOX ONLY, not for the trainee before the rep)\nimport csv, io, json\nfrom collections import Counter\n\n\n%s" % (
                p["id"], inspect.getsource(p["ref"])))
        ex = "\n".join("• " + show(p, a, w) for a, w in p["examples"])
        blocks.append((p, "*%s  %s*  (day %d, %s; time bar %d min; %d graded cases)\n%s\n%s" % (
            p["id"], p["title"], p["day"], DAYS[p["day"]], p["bar"], len(cases), p["text"], ex)))
    with open(os.path.join(HERE, "problems", "WEEK1_QUEUE.md"), "w") as fh:
        fh.write("\n\n".join(b for _, b in blocks) + "\n")
    json.dump([b for _, b in blocks], open(os.path.join(HERE, "scratch", "blocks.json"), "w"))
    grade = os.path.join(HERE, "tools", "grade.py")
    tot = 0
    for p in bank.P:
        low = p["id"].lower().replace("-", "_")
        r = subprocess.run([sys.executable, grade, p["id"], os.path.join(HERE, "reference", low + ".py")], capture_output=True, text=True)
        s = subprocess.run([sys.executable, grade, p["id"], os.path.join(HERE, "starter", low + ".py")], capture_output=True, text=True)
        n = len(json.load(open(os.path.join(HERE, "hidden", p["id"] + ".json")))["cases"])
        tot += n
        okr = r.returncode == 0 and r.stdout.rstrip().endswith("PASS")
        oks = s.returncode == 1 and "MISS" in s.stdout
        if not (okr and oks):
            bad += 1
        print("%s day %d bar %2d min cases %2d  reference %s (exit %d)  empty stub %s (exit %d)  %s" % (
            p["id"], p["day"], p["bar"], n, "PASS" if okr else "BAD", r.returncode,
            "MISS" if oks else "BAD", s.returncode, p["title"]))
    print("problems %d, hidden cases %d, time bars total %d min, faults %d" % (
        len(bank.P), tot, sum(p["bar"] for p in bank.P), bad))
    print("BUILD: PASS" if not bad and len(bank.P) == 21 else "BUILD: FAIL")
    return 0 if not bad and len(bank.P) == 21 else 1


if __name__ == "__main__":
    sys.exit(main())
