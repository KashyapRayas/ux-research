#!/usr/bin/env node
/**
 * WCAG 2.x contrast checker.
 *
 * Usage:
 *   node contrast.mjs "#8a8f98" "#0f1011"
 *   node contrast.mjs "#ffffff14" "#0f1011"   # translucent foreground: composited over the background
 *   node contrast.mjs --batch pairs.txt        # one "fg bg" pair per line; "//" or "# " starts a comment
 *
 * Colors: #rgb, #rgba, #rrggbb, #rrggbbaa. The background must be opaque, because a
 * translucent background has no color until you know what sits under it.
 *
 * Prints the ratio and pass/fail for AA normal (4.5:1), AA large (3:1),
 * AAA normal (7:1), AAA large (4.5:1), and UI components / borders (3:1).
 * Exit codes: 0 ok, 1 usage, 2 invalid input.
 */

const parse = (input) => {
  const hex = String(input).trim().replace(/^#/, "");
  if (!/^[0-9a-f]+$/i.test(hex) || ![3, 4, 6, 8].includes(hex.length)) {
    throw new Error(`unsupported color "${input}" (use #rgb, #rgba, #rrggbb, or #rrggbbaa)`);
  }
  const full = hex.length <= 4 ? [...hex].map((c) => c + c).join("") : hex;
  const channel = (i) => parseInt(full.slice(i, i + 2), 16) / 255;
  return { r: channel(0), g: channel(2), b: channel(4), a: full.length === 8 ? channel(6) : 1 };
};

// WCAG 2.2 relative luminance (sRGB).
const linear = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const luminance = ({ r, g, b }) => 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b);

// Browsers blend in sRGB: shown = fg * alpha + bg * (1 - alpha).
const composite = (fg, bg) => ({
  r: fg.r * fg.a + bg.r * (1 - fg.a),
  g: fg.g * fg.a + bg.g * (1 - fg.a),
  b: fg.b * fg.a + bg.b * (1 - fg.a),
  a: 1,
});

const toHex = ({ r, g, b }) =>
  "#" + [r, g, b].map((c) => Math.round(c * 255).toString(16).padStart(2, "0")).join("");

const contrast = (fgInput, bgInput) => {
  const bg = parse(bgInput);
  if (bg.a < 1) {
    throw new Error(`background "${bgInput}" is translucent; composite it onto what sits beneath it first`);
  }
  const fgRaw = parse(fgInput);
  const fg = fgRaw.a < 1 ? composite(fgRaw, bg) : fgRaw;
  const [hi, lo] = [luminance(fg), luminance(bg)].sort((x, y) => y - x);
  return { ratio: (hi + 0.05) / (lo + 0.05), shown: fgRaw.a < 1 ? toHex(fg) : null };
};

const report = (fg, bg) => {
  const { ratio, shown } = contrast(fg, bg);
  const row = (label, target) =>
    `  ${label.padEnd(26)} ${target.toFixed(1)}:1  ${ratio >= target ? "PASS" : "FAIL"}`;
  console.log(`\n${fg} on ${bg}  →  ${ratio.toFixed(2)}:1${shown ? `  (renders as ${shown})` : ""}`);
  console.log(row("AA normal text", 4.5));
  console.log(row("AA large text", 3));
  console.log(row("AAA normal text", 7));
  console.log(row("AAA large text", 4.5));
  console.log(row("UI component / border", 3));
};

const attempt = (fg, bg) => {
  try {
    report(fg, bg);
  } catch (error) {
    console.error(`contrast: ${error.message}`);
    process.exitCode = 2;
  }
};

const args = process.argv.slice(2);
if (args[0] === "--batch") {
  const { readFile } = await import("node:fs/promises");
  let text = "";
  try {
    text = await readFile(args[1], "utf8");
  } catch (error) {
    console.error(`contrast: cannot read "${args[1]}": ${error.message}`);
    process.exit(2);
  }
  for (const raw of text.split("\n")) {
    const line = raw.trim();
    if (!line || line.startsWith("//") || /^#\s/.test(line)) continue;
    const [fg, bg] = line.split(/\s+/);
    if (!bg) {
      console.error(`contrast: expected "fg bg", got "${line}"`);
      process.exitCode = 2;
      continue;
    }
    attempt(fg, bg);
  }
} else if (args.length >= 2) {
  attempt(args[0], args[1]);
} else {
  console.log("Usage: node contrast.mjs <foreground> <background>");
  console.log('Example: node contrast.mjs "#8a8f98" "#0f1011"');
  process.exitCode = 1;
}
