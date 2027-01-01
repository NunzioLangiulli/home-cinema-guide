// Checks for tv/index.html, the page opened in a TV's browser. Run: node tools/test_tv_page.mjs
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { test } from "node:test";

const at = (path) => new URL("../" + path, import.meta.url);
const html = readFileSync(at("tv/index.html"), "utf8");
const code = html.replace(/<!--[\s\S]*?-->/g, "");
const files = [...html.matchAll(/data-file="([^"]+)"/g)].map((m) => m[1]);

test("every pattern has its two videos and its picture", () => {
  assert.equal(files.length, 5);
  for (const name of files)
    for (const path of [`h264/${name}.mp4`, `${name}.mp4`, `${name}.png`])
      assert.ok(existsSync(at("assets/patterns/" + path)), path);
});
test("nothing that the browser of a 2018 TV does not know", () => {
  for (const word of [/=>/, /\b(let|const|async|await)\s/, /\?\./, /\?\?/, /`/, /[\s;{](row-|column-)?gap\s*:/, /\bclamp\(/, /\binset\s*:/, /aspect-ratio\s*:/, /:focus-visible/, /\.(replaceAll|flat|at|append|replaceChildren|closest)\(/])
    assert.ok(!word.test(code), String(word));
});
test("nothing is loaded from other sites", () => assert.ok(!/(src|href)="(https?:)?\/\//.test(code)));
test("every text is in both languages", () => {
  const count = (lang) => html.split(`lang="${lang}"`).length;
  assert.equal(count("en") - 1, count("it")); // one more in English: the page itself
});
