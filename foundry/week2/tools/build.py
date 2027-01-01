"""Build the Week 2 DRAFT queue from bank.py: posted statements, box-only hidden tests,
starters, references; then grade every reference (must PASS) and every empty starter (must MISS)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import bank
sys.path.insert(0, os.path.join(HERE, "tools"))
import grade

DAYS = {1: "comprehensions", 2: "generators", 3: "JSON and CSV", 4: "Big-O", 5: "JS arrays and objects",
        6: "JS map, filter, reduce", 7: "SQL kickoff"}
EXT = {"py": "py", "gen": "py", "js": "js", "sql": "sql"}
bad = []
assert len(bank.P) == 21 and all(sum(1 for p in bank.P if p["day"] == d) == 3 for d in DAYS)
for d in ("problems", "hidden", "starter", "reference", "scratch"):
    os.makedirs(os.path.join(HERE, d), exist_ok=True)


def js_wants(path, fn, argl):
    r = subprocess.run(["node", os.path.join(HERE, "tools", "js_run.js"), path, fn], input=json.dumps(argl),
                       capture_output=True, text=True, timeout=30)
    res = json.loads(r.stdout)
    assert isinstance(res, list) and all("got" in x for x in res), res
    return [x["got"] for x in res]


def py_want(p, args):
    import copy
    try:
        got = p["ref"](*copy.deepcopy(list(args)))
        if p["kind"] == "gen":
            got = list(got)
    except ValueError:
        return bank.RAISES
    return json.loads(json.dumps(got))


blocks, ncases, bars = {}, 0, 0
for p in bank.P:
    pid, kind, low = p["id"], p["kind"], p["id"].lower().replace("-", "_")
    refp = os.path.join(HERE, "reference", low + "." + EXT[kind])
    stp = os.path.join(HERE, "starter", low + "." + EXT[kind])
    ex_lines = []
    if kind == "sql":
        open(refp, "w").write(p["ref"] + "\n")
        open(stp, "w").write("SELECT 1\n")
        seeds = [bank.SEED_PUBLIC, bank.SEED_HIDDEN] + list(bank.SEEDS_MORE)
        if len(seeds) != 6 or len(set(seeds)) != 6:
            bad.append("%s wants 6 different databases, has %d" % (pid, len(set(seeds))))
        wants = [grade.run_sql(bank.SCHEMA, s, p["ref"]) for s in seeds]
        pub = wants[0]
        if pub != p["examples"]:
            bad.append("%s public rows differ from hand rows: %r" % (pid, pub))
        if not all(wants):
            bad.append("%s empty result" % pid)
        cases = [dict(seed=s, want=w) for s, w in zip(seeds, wants)]
        spec = dict(id=pid, kind=kind, bar_min=p["bar"], schema=bank.SCHEMA, cases=cases)
        ex_lines.append("• on the posted rows the result is `%s`" % json.dumps(pub))
        graded = "%d graded databases (the posted rows and %d unposted sets)" % (len(cases), len(cases) - 1)
    else:
        argl = [list(a) for a, _ in p["examples"]] + [list(a) for a in p["hidden"]]
        keys = [json.dumps(a) for a in argl]
        if len(set(keys)) != len(keys):
            bad.append("%s duplicate case" % pid)
        if kind == "js":
            open(refp, "w").write(p["ref"])
            open(stp, "w").write("function %s() {\n}\n" % p["fn"])
            wants = js_wants(refp, p["fn"], argl)
        else:
            import inspect
            open(refp, "w").write("import csv, io, json, re\n\n\n" + inspect.getsource(p["ref"]))
            open(stp, "w").write("def %s(*args):\n    pass\n" % p["fn"])
            wants = [py_want(p, a) for a in argl]
        for (a, w), got in zip(p["examples"], wants):
            w = json.loads(json.dumps(w))
            if got != w:
                bad.append("%s example mismatch %r: %r" % (pid, a, got))
            if kind == "js":
                call = "%s(%s)" % (p["fn"], ", ".join(json.dumps(x) for x in a))
                ex_lines.append("• `%s` returns `%s`" % (call, json.dumps(w)))
            else:
                call = "%s(%s)" % (p["fn"], ", ".join(repr(x) for x in a))
                verb = "yields, in order," if kind == "gen" else "returns"
                ex_lines.append("• `%s` raises ValueError" % call if w == bank.RAISES else "• `%s` %s `%r`" % (call, verb, w if kind != "gen" else w))
        cases = [dict(args=a, want=w) for a, w in zip(argl, wants)]
        spec = dict(id=pid, kind=kind, fn=p["fn"], bar_min=p["bar"], cases=cases)
        graded = "%d graded cases" % len(cases)
    json.dump(spec, open(os.path.join(HERE, "hidden", pid + ".json"), "w"), sort_keys=True)
    ncases += len(cases)
    bars += p["bar"]
    blocks.setdefault(p["day"], []).append("*%s  %s*  (session %d, %s; time bar %d min; %s)\n%s\n%s" % (
        pid, p["title"], p["day"], DAYS[p["day"]], p["bar"], graded, p["text"], "\n".join(ex_lines)))
    for path, want_rc, label in ((refp, 0, "reference"), (stp, 1, "empty starter")):
        rc = subprocess.run([sys.executable, os.path.join(HERE, "tools", "grade.py"), pid, path], capture_output=True, text=True)
        print("%-9s %-14s exit %d  %s" % (pid, label, rc.returncode, rc.stdout.strip().splitlines()[0][:90]))
        if rc.returncode != want_rc:
            bad.append("%s %s exit %d, want %d" % (pid, label, rc.returncode, want_rc))

lib = "Library schema and the posted rows for session 7 (SQLite):\n```\n%s\n%s\n```" % (bank.SCHEMA, bank.SEED_PUBLIC)
msgs = {}
for d in DAYS:
    body = "*WEEK 2 DRAFT, session %d of 7: %s*\n\n" % (d, DAYS[d]) + "\n\n".join(blocks[d])
    if d == 7:
        body += "\n\n" + lib
    msgs[d] = body
json.dump(msgs, open(os.path.join(HERE, "scratch", "blocks.json"), "w"), indent=1)
open(os.path.join(HERE, "problems", "WEEK2_QUEUE_DRAFT.md"), "w").write("\n\n".join(msgs[d] for d in DAYS) + "\n")
for d in DAYS:
    n = len(msgs[d])
    if n >= 3900 or any(c in msgs[d] for c in "<>&"):
        bad.append("session %d message: %d chars or a barred character" % (d, n))
    print("session %d message %d chars" % (d, n))
kinds = {k: sum(1 for p in bank.P if p["kind"] == k) for k in ("py", "gen", "js", "sql")}
print("problems %d (%s), cases %d, bars %d min" % (len(bank.P), kinds, ncases, bars))
for b in bad:
    print("BAD", b)
print("BUILD: %s" % ("FAIL" if bad else "PASS"))
sys.exit(1 if bad else 0)
