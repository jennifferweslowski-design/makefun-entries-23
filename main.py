"""Emit the judged Node.js program as this entry's text artifact."""

import os

PROGRAM = """// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

// Valid JSON may carry surrounding whitespace, which JSON.parse accepts.
const input = fs.readFileSync(0, "utf8");
const records = input.trim() ? JSON.parse(input) : [];

const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly so negative ids order numerically too.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(PROGRAM)
    else:
        print(PROGRAM, end="")


if __name__ == "__main__":
    main()
