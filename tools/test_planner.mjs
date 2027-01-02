// Checks for the room planner: its formulas against tools/charts/room.py and the tables of the site. Run: node tools/test_planner.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

const source = readFileSync(new URL("../assets/javascripts/planner.js", import.meta.url), "utf8");
const G = new Function(source.slice(source.indexOf("  var G ="), source.indexOf("  /* ---------- End of the geometry")) + "\nreturn G;")();
const room = (more) => ({ size: 65, res: "4k", dist: 2.7, bottom: 0.75, eye: 1.15, w: 4.6, d: 5.2, h: 2.5, layout: "5.1", top: "ceiling", ...more });
const one = (list, id) => list.find((p) => p.id === id);

test("distances match the table of the room page", () => {
  for (const [inches, near, far] of [[43, 1.3, 1.8], [55, 1.7, 2.3], [65, 2.0, 2.7], [77, 2.3, 3.2], [100, 3.0, 4.1]]) {
    assert.equal(G.distanceFor(inches, 40).toFixed(1), near.toFixed(1));
    assert.equal(G.distanceFor(inches, 30).toFixed(1), far.toFixed(1));
  }
  assert.ok(Math.abs(G.angle(65, G.distanceFor(65, 35)) - 35) < 1e-9);
});
test("resolution matches the page: 92 pixels per degree from the 40 degree seat, HD at 60 from 2.6 m", () => {
  assert.equal(Math.round(G.ppd(65, G.distanceFor(65, 40), "4k")), 92);
  assert.equal(Math.round(G.ppd(65, 2.58, "hd")), 60);
});
test("height: a 65 inch TV at eye height starts at 75 cm; above a fireplace it is 16 degrees up", () => {
  assert.equal(G.centered(room()).toFixed(2), "0.75");
  assert.equal(Math.round(G.tilt(room({ bottom: 1.9 - G.height(65) / 2 }))), 16);
});
test("the best TV for a distance is the one nearest to 35 degrees", () => {
  assert.equal(G.bestSize(2.3, 35), 65);
  assert.equal(G.bestSize(1, 35), 32);
});
test("every layout has the right number of speakers, all inside the room", () => {
  for (const layout of ["2.1", "3.1", "5.1", "7.1", "5.1.2", "5.1.4", "7.1.4", "9.1.6"])
    for (const top of ["ceiling", "up"]) for (const w of [2, 3, 4.6, 9]) for (const dist of [0.8, 2.7, 4.9]) for (const d of [5, 10]) {
      const list = G.speakers(room({ layout, top, w, dist, d })), [ear, , above] = G.parts(layout);
      const count = (kinds) => list.filter((p) => kinds.includes(p.kind)).reduce((n, p) => n + (p.pair ? 2 : 1), 0);
      assert.equal(count(["front", "around"]), ear, layout);
      assert.equal(count(["top"]), above, layout);
      for (const p of list) {
        assert.ok(p.x >= 0 && p.x <= w / 2 && p.y > 0 && p.y <= d && p.z <= 2.5, `${layout} ${p.id} ${JSON.stringify(p)}`);
        assert.ok(Number.isFinite(p.angle));
        if (!p.ok) assert.ok(p.why, `${layout} ${p.id}: marked without a reason`);
      }
    }
  assert.equal(G.speakers(room({ layout: "tv" })).length, 0);
});
test("in the example room everything fits; the usual problems are found", () => {
  for (const layout of ["5.1", "7.1", "5.1.4", "7.1.4", "9.1.6"]) assert.deepEqual(G.speakers(room({ layout })).filter((p) => !p.ok), [], layout);
  assert.equal(one(G.speakers(room({ layout: "7.1", d: 3.2 })), "B").why, "behind");
  assert.equal(one(G.speakers(room({ dist: 2.9, d: 3 })), "S").why, "wall");
  assert.equal(one(G.speakers(room({ w: 2.2, dist: 3.5 })), "LR").why, "narrow");
  assert.equal(one(G.speakers(room({ layout: "5.1.2", top: "up", h: 2.2 })), "TU").why, "low");
});
test("limits found in the review", () => {
  const big = one(G.speakers(room({ size: 98, w: 2.4 })), "LR");
  assert.deepEqual([big.ok, big.why], [false, "noside"]);                                   // speakers in front of the screen
  assert.equal(one(G.speakers(room({ layout: "7.1", dist: 4.2 })), "B").ok, true);          // exactly 1 m behind the seat
  assert.equal(one(G.speakers(room({ layout: "7.1", dist: 4.3 })), "B").ok, false);
  const low = one(G.speakers(room({ bottom: 0.1 })), "C");
  assert.ok(low.z > 0.1 + G.height(65));                                                    // no space below: the center goes above
  const up = G.speakers(room({ layout: "7.1.4", top: "up" }));
  assert.deepEqual([one(up, "TRU").x, one(up, "TRU").y], [one(up, "B").x, one(up, "B").y]);
  assert.ok(one(up, "TFU").z <= 2.5 / 2 + 1e-9);                                            // at most half the height of the wall
  const t = one(up, "TFU"), rise = 2 * 2.5 - t.z - 1.15;
  assert.equal(t.bounce.path.toFixed(6), Math.hypot(t.x, 2.7 - t.y, rise).toFixed(6));
  assert.equal(one(G.speakers(room({ layout: "5.1.2", top: "up", dist: 0.8, size: 32 })), "TU").why, "upnear");
  for (let dist = 1; dist < 5; dist += 0.05) for (const p of G.speakers(room({ layout: "9.1.6", dist }))) assert.equal(p.ok, !p.why || ["far", "lowish"].includes(p.why), `${p.id} ${dist}`);
});
test("the whole script can be read, and both languages have the same texts", () => {
  new Function(source);
  const T = (it) => new Function("IT", source.slice(source.indexOf("  var T = IT"), source.indexOf("  T.names2")) + "\nreturn T;")(it);
  const shape = (o) => typeof o !== "object" ? typeof o : Object.entries(o).map(([k, v]) => [k, shape(v)]);
  assert.deepEqual(shape(T(true)), shape(T(false)));
});
test("the colors of the drawings reach old browsers too", () => {
  const css = readFileSync(new URL("../assets/stylesheets/extra.css", import.meta.url), "utf8");
  const rules = [...css.matchAll(/([^{}]+)\{[^{}]*--c-(?:ink|1):[^{}]*\}/g)].map((m) => m[1]);
  assert.ok(rules.length >= 2 && rules.every((r) => !/^[^/]*:(is|has|where)\(/.test(r.replace(/\/\*[\s\S]*?\*\//g, ""))), rules.join());
});
test("only what a 2018 browser knows", () => {
  const code = source.replace(/\/\*[\s\S]*?\*\/|\/\/.*/g, "");
  for (const word of [/=>/, /\b(let|const|async|await)\s/, /\?\./, /\?\?/, /`/, /\.(replaceAll|flat|at|replaceChildren|includes)\(/]) assert.ok(!word.test(code), String(word));
});
