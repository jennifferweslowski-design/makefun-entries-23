// Mask API keys, email addresses and card numbers in log text,
// applying the three replacements in the order the brief specifies.
import { readdirSync, readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";

const KEY = /(sk|pk|mfk)_[A-Za-z0-9_-]{12,}/g;
const EMAIL = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g;
const CARD = /\b(?:\d{4}[- ]?){3}\d{4}\b/g;

function redact(text) {
  // Cheap presence checks skip a full regex pass on clean chunks,
  // while the replacement order stays exactly as specified.
  if (text.includes("_")) text = text.replace(KEY, "[KEY]");
  if (text.includes("@")) text = text.replace(EMAIL, "[EMAIL]");
  if (/\d/.test(text)) text = text.replace(CARD, "[CARD]");
  return text;
}

if (existsSync("/input")) {
  mkdirSync("/output", { recursive: true });
  for (const name of readdirSync("/input")) {
    if (!name.endsWith(".in")) continue;
    const raw = readFileSync("/input/" + name, "utf8");
    writeFileSync("/output/" + name.slice(0, -3) + ".out", redact(raw));
  }
} else {
  process.stdout.write(redact(readFileSync(0, "utf8")));
}
