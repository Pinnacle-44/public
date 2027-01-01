"""Grade one submission against a problem's hidden tests.
Usage: python3 tools/grade.py W1-07 SUBMISSION_FILE [--show]
Exit 0 only when every case passes (no partial credit); 1 on any miss; 2 on a
usage or load error. --show prints the input, wanted and got values of each
missed case (for the review AFTER the rep, never during it)."""
import copy, importlib.util, json, os, signal, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAISES = "__raises__ValueError"


class Slow(Exception):
    pass


def _alarm(*_):
    raise Slow()


def run_case(fn, case):
    args = copy.deepcopy(case["args"])
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(5)
    try:
        got = fn(*args)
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
    return norm == case["want"], repr(got)


def main(argv):
    show = "--show" in argv
    argv = [a for a in argv if a != "--show"]
    if len(argv) != 2:
        print(__doc__)
        return 2
    pid, path = argv
    try:
        spec = json.load(open(os.path.join(HERE, "hidden", pid + ".json")))
        mod_spec = importlib.util.spec_from_file_location("submission", path)
        mod = importlib.util.module_from_spec(mod_spec)
        mod_spec.loader.exec_module(mod)
        fn = getattr(mod, spec["fn"])
    except Exception as err:
        print("%s: LOAD ERROR %s: %s" % (pid, type(err).__name__, err))
        return 2
    missed = []
    for n, case in enumerate(spec["cases"], 1):
        ok, got = run_case(fn, case)
        if not ok:
            missed.append((n, case, got))
    total = len(spec["cases"])
    print("%s %s: %d/%d cases, time bar %d min: %s" % (
        pid, spec["fn"], total - len(missed), total, spec["bar_min"], "PASS" if not missed else "MISS"))
    for n, case, got in missed:
        if show:
            print("  case %d: args %s\n    want %s\n    got  %s" % (
                n, json.dumps(case["args"]), "ValueError" if case["want"] == RAISES else json.dumps(case["want"]), got))
        else:
            print("  case %d missed" % n)
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
