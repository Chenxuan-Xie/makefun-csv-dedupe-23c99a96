import os

ENTRY = """// Fast CSV dedupe in one pass: split once, keep each data row the
// first time its whole line is seen (Set lookup), then join once.
// That is O(n) time with no per-row regex, parsing, or re-scanning,
// and first occurrences stay in their original order.
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';

const name = readdirSync('/input')[0];
const lines = readFileSync('/input/' + name, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line

const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header, once, unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (seen.has(row)) continue; // exact duplicate of an earlier data row
  seen.add(row);
  out.push(row);
}

const text = out.length ? out.join('\\n') + '\\n' : '';
writeFileSync('/output/' + name.replace(/\\.in$/, '.out'), text);
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(ENTRY)


main()
