"""Grade one Week 2 submission against a problem's hidden tests.
Usage: python3 tools/grade.py W2-07 SUBMISSION_FILE [--show]
Python problems take a .py file, JavaScript problems a .js file (run with node),
SQL problems a file holding one SELECT (run on six seed databases, five unposted).
Exit 0 only when every case passes (no partial credit); 1 on any miss; 2 on a
usage or load error. --show prints each missed case (AFTER the rep only)."""
import copy, importlib.util, itertools, json, os, signal, sqlite3, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAISES = "__raises__ValueError"
CAP = 200000


class Slow(Exception):
    pass


def _alarm(*_):
    raise Slow()


def run_py(fn, case, gen):
    args = copy.deepcopy(case["args"])
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(5)
    try:
        got = fn(*args)
        if gen:
            if isinstance(got, (list, tuple, str, dict, set)) or got is None or iter(got) is not got:
                return False, "not a generator: returned %s" % type(got).__name__
            got = list(itertools.islice(got, CAP))
    except Slow:
        return False, "TIMEOUT (5 s)"
    except ValueError as err:
        return case["want"] == RAISES, "raised " + type(err).__name__
    except Exception as err:
        return False, "raised %s: %s" % (type(err).__name__, err)
    finally:
        signal.alarm(0)
    if case["want"] == RAISES:
        return False, "no ValueError; returned %r" % (got,)
    try:
        norm = json.loads(json.dumps(got))
    except (TypeError, ValueError):
        return False, "returned a value JSON cannot hold: %r" % (got,)
    return norm == case["want"], repr(got)[:300]


def run_js(path, fn, cases):
    """Returns a list of (ok, got text), or raises RuntimeError on a load fault."""
    try:
        r = subprocess.run(["node", os.path.join(HERE, "tools", "js_run.js"), path, fn],
                           input=json.dumps([c["args"] for c in cases]), capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        return [(False, "TIMEOUT (20 s for the whole file)")] * len(cases)
    try:
        res = json.loads(r.stdout)
    except ValueError:
        raise RuntimeError("node gave no result: " + (r.stderr.strip().splitlines() or ["?"])[-1])
    if isinstance(res, dict):
        raise RuntimeError(res["load"])
    out = []
    for c, x in zip(cases, res):
        if "err" in x:
            out.append((False, "threw " + x["err"]))
        elif "undef" in x:
            out.append((False, "returned undefined"))
        else:
            out.append((x["got"] == c["want"], json.dumps(x["got"])[:300]))
    return out


def run_sql(schema, seed, sql):
    db = sqlite3.connect(":memory:")
    db.executescript(schema + "\n" + seed)
    return [list(r) for r in db.execute(sql).fetchall()]


def grade_sql(spec, path):
    sql = open(path).read().strip().rstrip(";").strip()
    if ";" in sql or not sql.lower().startswith(("select", "with")):
        return [(False, "one SELECT statement only")] * len(spec["cases"])
    out = []
    for c in spec["cases"]:
        try:
            got = run_sql(spec["schema"], c["seed"], sql)
        except sqlite3.Error as err:
            out.append((False, "SQL error: %s" % err))
            continue
        out.append((got == c["want"], json.dumps(got)[:300]))
    return out


def main(argv):
    show = "--show" in argv
    argv = [a for a in argv if a != "--show"]
    if len(argv) != 2:
        print(__doc__)
        return 2
    pid, path = argv
    try:
        spec = json.load(open(os.path.join(HERE, "hidden", pid + ".json")))
        kind = spec["kind"]
        if kind in ("py", "gen"):
            mod_spec = importlib.util.spec_from_file_location("submission", path)
            mod = importlib.util.module_from_spec(mod_spec)
            mod_spec.loader.exec_module(mod)
            fn = getattr(mod, spec["fn"])
            res = [run_py(fn, c, kind == "gen") for c in spec["cases"]]
        elif kind == "js":
            res = run_js(path, spec["fn"], spec["cases"])
        else:
            res = grade_sql(spec, path)
    except Exception as err:
        print("%s: LOAD ERROR %s: %s" % (pid, type(err).__name__, err))
        return 2
    missed = [(n, c, got) for n, (c, (ok, got)) in enumerate(zip(spec["cases"], res), 1) if not ok]
    total = len(spec["cases"])
    print("%s %s: %d/%d cases, time bar %d min: %s" % (
        pid, spec.get("fn") or "query", total - len(missed), total, spec["bar_min"], "PASS" if not missed else "MISS"))
    for n, case, got in missed:
        if show:
            a = json.dumps(case["args"])[:300] if "args" in case else "seed %d" % n
            print("  case %d: %s\n    want %s\n    got  %s" % (
                n, a, "ValueError" if case["want"] == RAISES else json.dumps(case["want"])[:300], got))
        else:
            print("  case %d missed" % n)
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
