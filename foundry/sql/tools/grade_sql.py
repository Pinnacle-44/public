"""Grade one SQL submission. Usage: python3 tools/grade_sql.py S2-07 FILE
FILE holds one SELECT statement. Runs it on a fresh in-memory copy of the seed
database and compares the rows, in order, with the hidden expected rows (column
names are not compared; column count and order are). The same query is then run on the unposted seed databases
(box only); every case must match. Exit 0 PASS, 1 MISS, 2 error."""
import json, os, sqlite3, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)


def run(sql, seed=None):
    import bank_sql
    db = sqlite3.connect(":memory:")
    db.executescript(bank_sql.SCHEMA + "\n" + (seed or bank_sql.SEED))
    return [list(r) for r in db.execute(sql).fetchall()]


def main(argv):
    show = "--show" in argv
    argv = [a for a in argv if a != "--show"]
    if len(argv) != 2:
        print(__doc__)
        return 2
    doc = json.load(open(os.path.join(HERE, "hidden", argv[0] + ".json")))
    want = doc["rows"]
    sp = os.path.join(HERE, "hidden", "seeds_unposted.json")
    seeds = json.load(open(sp)) if os.path.exists(sp) else []
    extra = doc.get("seed_rows", [])
    if len(extra) != len(seeds):
        print("%s: grader error (unposted seeds and expected rows do not line up)" % argv[0])
        return 2
    sql = open(argv[1]).read().strip().rstrip(";")
    if ";" in sql or not sql.lower().startswith(("select", "with")):
        print("%s: MISS (one SELECT statement only)" % argv[0])
        return 1
    try:
        got = run(sql)
    except sqlite3.Error as err:
        print("%s: MISS (SQL error: %s)" % (argv[0], err))
        return 1
    ok = got == want
    passed = int(ok)
    for s, w in zip(seeds, extra):
        try:
            passed += run(sql, s) == w
        except sqlite3.Error:
            pass
    total = 1 + len(seeds)
    allok = passed == total
    print("%s: %s (%d of %d cases; posted seed: %d rows returned, %d wanted)" % (argv[0], "PASS" if allok else "MISS", passed, total, len(got), len(want)))
    if show and not ok:
        print("  want %s\n  got  %s" % (json.dumps(want), json.dumps(got)))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
