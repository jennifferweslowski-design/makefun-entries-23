// Validate IBAN candidates with the ISO 13616 mod-97 checksum.
// One candidate per input line; one "<CC> VALID|INVALID" line out each.
import { readdirSync, readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";

const SHAPE = /^[A-Z]{2}\d{2}[A-Z0-9]+$/;

function isValidIban(code) {
  if (code.length < 15 || code.length > 34) return false;
  if (!SHAPE.test(code)) return false;
  // Move the first four characters to the end, expand letters to
  // two digits (A=10 .. Z=35), and fold everything modulo 97.
  let remainder = 0;
  for (let i = 0; i < code.length; i++) {
    const ch = code.charCodeAt((i + 4) % code.length);
    if (ch >= 65 && ch <= 90) {
      const value = ch - 55;
      remainder = (remainder * 10 + Math.floor(value / 10)) % 97;
      remainder = (remainder * 10 + (value % 10)) % 97;
    } else {
      remainder = (remainder * 10 + (ch - 48)) % 97;
    }
  }
  return remainder === 1;
}

function validateBatch(text) {
  const lines = text.split("\n");
  if (lines.length && lines[lines.length - 1] === "") lines.pop();
  const out = new Array(lines.length);
  for (let i = 0; i < lines.length; i++) {
    const code = lines[i].replace(/ /g, "").toUpperCase().trim();
    const a = code.charCodeAt(0);
    const b = code.charCodeAt(1);
    const country =
      a >= 65 && a <= 90 && b >= 65 && b <= 90 ? code.slice(0, 2) : "XX";
    out[i] = country + (isValidIban(code) ? " VALID" : " INVALID");
  }
  return out.join("\n") + (out.length ? "\n" : "");
}

if (existsSync("/input")) {
  mkdirSync("/output", { recursive: true });
  for (const name of readdirSync("/input")) {
    if (!name.endsWith(".in")) continue;
    const raw = readFileSync("/input/" + name, "utf8");
    writeFileSync("/output/" + name.slice(0, -3) + ".out", validateBatch(raw));
  }
} else {
  process.stdout.write(validateBatch(readFileSync(0, "utf8")));
}
