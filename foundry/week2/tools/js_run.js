// Runs one JS submission on a list of argument lists read from stdin; prints one JSON list of results.
const fs = require("fs");
const file = process.argv[2], fn = process.argv[3];
const m = { exports: {} };
let f;
try {
  const src = fs.readFileSync(file, "utf8");
  f = new Function("module", "exports", "require", src + "\n;return (typeof " + fn + " === 'function') ? " + fn + " : module.exports['" + fn + "'];")(m, m.exports, require);
} catch (e) { console.log(JSON.stringify({ load: String(e) })); process.exit(0); }
if (typeof f !== "function") { console.log(JSON.stringify({ load: "no function named " + fn })); process.exit(0); }
const cases = JSON.parse(fs.readFileSync(0, "utf8"));
const out = cases.map(args => {
  try {
    const g = f(...JSON.parse(JSON.stringify(args)));
    if (g === undefined) return { undef: true };
    return { got: JSON.parse(JSON.stringify(g)) };
  } catch (e) { return { err: String(e) }; }
});
console.log(JSON.stringify(out));
