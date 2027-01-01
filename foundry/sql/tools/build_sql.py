"""Builds the SQL starter draft: statements, hidden expected rows (posted seed plus each unposted seed database in
hidden/seeds_unposted.json), reference files; checks them; then writes hidden/SHA256SUMS and SHA256SUMS itself. Stops with nothing written if the
unposted seeds are missing or a reference query fails on one. The two hash lists are written only after BUILD passes with
0 faults and every listed file is there; otherwise both are left as they were. Usage: python3 tools/build_sql.py"""
import hashlib, json, os, sqlite3, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "tools"))
import bank_sql, grade_sql
N_UNPOSTED = 5
SP = os.path.join(HERE, "hidden", "seeds_unposted.json")
# The unposted seed databases are a fixed box-only input: this builder reads them and never makes new ones.
if not os.path.exists(SP):
    print("STOP: hidden/seeds_unposted.json is missing (the unposted seed databases); nothing written")
    print("BUILD: FAIL")
    sys.exit(1)
try:
    SEEDS = json.load(open(SP))
except ValueError as err:
    print("STOP: hidden/seeds_unposted.json does not parse (%s); nothing written" % err)
    print("BUILD: FAIL")
    sys.exit(1)
if not (isinstance(SEEDS, list) and len(SEEDS) == N_UNPOSTED and all(isinstance(s, str) and s.strip() for s in SEEDS)):
    print("STOP: hidden/seeds_unposted.json must hold %d seed scripts; nothing written" % N_UNPOSTED)
    print("BUILD: FAIL")
    sys.exit(1)
# Expected rows for every problem on every seed first, so a reference that fails on one seed stops the build before any file is written.
docs = []
for n, (tier, bar, prompt, ref, hand) in enumerate(bank_sql.Q, 1):
    pid = "S2-%02d" % n
    try:
        rows = grade_sql.run(ref)
        seed_rows = [grade_sql.run(ref, s) for s in SEEDS]
    except sqlite3.Error as err:
        print("STOP: %s reference query failed on a seed database (%s); nothing written" % (pid, err))
        print("BUILD: FAIL")
        sys.exit(1)
    if not all(seed_rows):
        print("STOP: %s reference query returns no rows on unposted seed %d; nothing written" % (pid, [bool(r) for r in seed_rows].index(False) + 1))
        print("BUILD: FAIL")
        sys.exit(1)
    docs.append({"id": pid, "bar_min": bar, "rows": rows, "seed_rows": seed_rows})
bad = 0
cases = 0
lines = []
os.makedirs(os.path.join(HERE, "reference"), exist_ok=True)
for n, (tier, bar, prompt, ref, hand) in enumerate(bank_sql.Q, 1):
    pid = "S2-%02d" % n
    doc = docs[n - 1]
    rows = doc["rows"]
    cases += 1 + len(doc["seed_rows"])
    if hand is not None and rows != hand:
        bad += 1
        print("HAND MISMATCH", pid, rows, hand)
    json.dump(doc, open(os.path.join(HERE, "hidden", pid + ".json"), "w"))
    open(os.path.join(HERE, "reference", pid + ".sql"), "w").write(ref + ";\n")
    open(os.path.join(HERE, "scratch", "wrong.sql"), "w").write("SELECT 1;\n")
    g = os.path.join(HERE, "tools", "grade_sql.py")
    r = subprocess.run([sys.executable, g, pid, os.path.join(HERE, "reference", pid + ".sql")], capture_output=True, text=True)
    w = subprocess.run([sys.executable, g, pid, os.path.join(HERE, "scratch", "wrong.sql")], capture_output=True, text=True)
    if r.returncode != 0 or w.returncode != 1:
        bad += 1
    if "(%d of %d cases" % (1 + N_UNPOSTED, 1 + N_UNPOSTED) not in r.stdout:
        bad += 1
        print("CASE COUNT", pid, r.stdout.strip())
    print("%s %-8s bar %2d min rows %d hand-checked %s reference exit %d wrong-query exit %d" % (pid, tier, bar, len(rows), "yes" if hand is not None else "no", r.returncode, w.returncode))
    lines.append("*%s* (%s, %d min) %s" % (pid, tier, bar, prompt))
open(os.path.join(HERE, "problems", "SQL_STARTER_DRAFT.md"), "w").write("\n".join(lines) + "\n")
print("queries %d, graded cases %d (posted seed plus %d unposted), time bars total %d min, faults %d" % (len(bank_sql.Q), cases, N_UNPOSTED, sum(q[1] for q in bank_sql.Q), bad))
if bad:
    print("SUMS: not written (build has faults); hidden/SHA256SUMS and SHA256SUMS left as they were")
    print("BUILD: FAIL")
    sys.exit(1)
# Hash lists, in the pinned line order. hidden/SHA256SUMS first, because SHA256SUMS lists it.
SUMS_HIDDEN = ["./hidden/S2-%02d.json" % n for n in range(1, len(bank_sql.Q) + 1)] + ["./hidden/seeds_unposted.json"]
SUMS_TOP = ["./problems/SQL_STARTER_DRAFT.md", "./tools/grade_sql.py", "./bank_sql.py", "./hidden/SHA256SUMS"]


def sums_text(paths, given=None):
    out = []
    for rel in paths:
        if given is not None and rel in given:
            data = given[rel]
        else:
            full = os.path.join(HERE, rel[2:])
            if not os.path.isfile(full):
                return None, rel
            data = open(full, "rb").read()
        out.append("%s  %s\n" % (hashlib.sha256(data).hexdigest(), rel))
    return "".join(out), None


# Both lists are worked out in memory before either is written; a missing listed file stops with neither written.
hid_text, miss = sums_text(SUMS_HIDDEN)
top_text = None
if miss is None:
    top_text, miss = sums_text(SUMS_TOP, {"./hidden/SHA256SUMS": hid_text.encode()})
if miss is not None:
    print("STOP: %s is listed in the hash lists and is missing; hidden/SHA256SUMS and SHA256SUMS not written" % miss)
    print("BUILD: FAIL")
    sys.exit(1)
for rel, text in (("hidden/SHA256SUMS", hid_text), ("SHA256SUMS", top_text)):
    full = os.path.join(HERE, rel)
    tmp = full + ".tmp"
    open(tmp, "w").write(text)
    os.replace(tmp, full)
    print("SUMS: wrote %s (%d lines) %s" % (rel, text.count("\n"), hashlib.sha256(text.encode()).hexdigest()))
print("BUILD: PASS")
sys.exit(0)
