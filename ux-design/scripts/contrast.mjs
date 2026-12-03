#!/usr/bin/env node
/**
 * WCAG 2.x contrast checker.
 *
 * Usage:
 *   node contrast.mjs "#8a8f98" "#0f1011"
 *   node contrast.mjs "#fff" "#000"
 *   node contrast.mjs --batch pairs.txt   # one "fg bg" pair per line
 *
 * Outputs the contrast ratio and pass/fail for:
 *   AA normal text (4.5:1) · AA large text (3:1)
 *   AAA normal (7:1) · AAA large (4.5:1) · UI components (3:1)
 */

const parse = (input) => {
  if (typeof input !== "string") throw new Error("Color must be a string");
  let hex = input.trim().replace(/^#/, "");
  if (hex.length === 3 || hex.length === 4) {
    hex = hex
      .slice(0, hex.length === 4 ? 3 : 3)
      .split("")
      .map((c) => c + c)
      .join("");
  }
  if (hex.length !== 6 && hex.length !== 8) {
    throw new Error(`Unsupported color "${input}" — use #rgb, #rgba, #rrggbb, or #rrggbbaa`);
  }
  return [0, 2, 4].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);
};

const linear = (c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);

const luminance = (rgb) => {
  const [r, g, b] = rgb.map(linear);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};

const ratio = (fg, bg) => {
  const l1 = luminance(parse(fg));
  const l2 = luminance(parse(bg));
  const [hi, lo] = l1 > l2 ? [l1, l2] : [l2, l1];
  return (hi + 0.05) / (lo + 0.05);
};

const pass = (r, target) => (r >= target ? "PASS" : "FAIL");

const report = (fg, bg) => {
  const r = ratio(fg, bg);
  const line = (label, target) =>
    `  ${label.padEnd(26)} ${target.toFixed(1)}:1  ${pass(r, target)}`;
  console.log(`\n${fg} on ${bg}  →  ${r.toFixed(2)}:1`);
  console.log(line("AA normal text", 4.5));
  console.log(line("AA large text", 3));
  console.log(line("AAA normal text", 7));
  console.log(line("AAA large text", 4.5));
  console.log(line("UI component / border", 3));
  return r;
};

const args = process.argv.slice(2);
if (args[0] === "--batch") {
  const fs = await import("node:fs/promises");
  const text = await fs.readFile(args[1], "utf8");
  for (const raw of text.split("\n")) {
    const line = raw.trim();
    if (!line || line.startsWith("#")) continue;
    const [fg, bg] = line.split(/\s+/);
    if (!fg || !bg) continue;
    report(fg, bg);
  }
} else if (args.length >= 2) {
  report(args[0], args[1]);
} else {
  console.log("Usage: node contrast.mjs <foreground> <background>");
  console.log('Example: node contrast.mjs "#8a8f98" "#0f1011"');
  process.exitCode = 1;
}
