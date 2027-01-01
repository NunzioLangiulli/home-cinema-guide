// Checks for the scripts that also run in a TV's browser. Run: node tools/test_site_scripts.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

const read = (path) => readFileSync(new URL("../" + path, import.meta.url), "utf8");
const bare = (text) => text.replace(/\/\*[\s\S]*?\*\/|\/\/.*|\{#[\s\S]*?#\}/g, "");

test("the picture viewer and the TV view use only what a 2018 browser knows", () => {
  for (const path of ["assets/javascripts/viewer.js", "assets/javascripts/tvmode.js", "overrides/main.html"])
    for (const word of [/=>/, /\b(let|const|async|await)\s/, /\?\./, /\?\?/, /`/, /\.(replaceAll|flat|at|replaceChildren)\(/])
      assert.ok(!word.test(bare(read(path))), `${path}: ${word}`);
});
test("the TV pages work on the same browsers", () => {
  for (const word of [/\?\./, /\?\?/, /\.(replaceAll|flat|at|replaceChildren)\(/])
    assert.ok(!word.test(bare(read("assets/javascripts/tv.js"))), String(word));
});
test("Back closes a picture: both files know the same function", () => {
  assert.ok(read("overrides/main.html").includes("window.hcBack") && read("assets/javascripts/viewer.js").includes("window.hcBack ="));
});
test("the site loads the viewer before the TV view, which needs it", () => {
  const config = read("mkdocs.yml");
  assert.ok(config.indexOf("viewer.js") > 0 && config.indexOf("viewer.js") < config.indexOf("tvmode.js") && config.includes("custom_dir: overrides"));
});
