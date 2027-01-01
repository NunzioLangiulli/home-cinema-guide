// Tests for the TV finder in assets/javascripts/tv.js. Run: node tools/test_tv_finder.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

const read = (path) => readFileSync(new URL("../" + path, import.meta.url), "utf8");

// The finder is a part of tv.js that needs no page: from plain() to the function that draws the picker.
const source = read("assets/javascripts/tv.js");
const part = source.slice(source.indexOf("  function plain("), source.indexOf("  function picker("));
const findModel = new Function(part + "\nreturn findModel;")();

const EXACT = {
  "QE55S95FATXXU": "samsung-s95f-2025",
  "QE65S90FATXZT": "samsung-s90f-2025",
  "qe65s90datxxu": "samsung-s90d-2024",
  "QE55QN90FATXXU": "samsung-qn90f-2025",
  "UE55U8000FKXXU": "samsung-u8000f-2025",
  "UE55DU8000KXXU": "samsung-du8000-2024",
  "UE55DU8000FXXU": "samsung-du8000-2024",
  "Samsung UE55DU8070UXZT": "samsung-du8000-2024",
  "OLED55C54LA": "lg-c5-2025",
  "LG OLED55C54LA.AEU": "lg-c5-2025",
  "OLED65C44LA.API": "lg-c4-2024",
  "OLED55G56LS.AEUQ": "lg-g5-2025",
  "55QNED85T6C.AEU": "lg-qned85t-2024",
  "43UN73006LC": "lg-un73-2020",
  "K-55XR80": "sony-bravia-8-2024",
  "K55XR80PAEP": "sony-bravia-8-2024",
  "K-55XR80M2": "sony-bravia-8-ii-2025",
  "K-55XR8M2": "sony-bravia-8-ii-2025",
  "K-65XR70": "sony-bravia-7-2024",
  "K-65XR5": "sony-bravia-5-2025",
  "Sony XR-55A95L": "sony-a95l-2023",
  "K-55XR35M2": "sony-bravia-3-ii-2026",
  "55OLED820/12": "philips-oled810-oled820-2025",
  "Philips 65OLED810/12": "philips-oled810-oled820-2025",
  "TV-55Z95BEG": "panasonic-z95b-2025",
  "TV-65Z95AEK": "panasonic-z95a-2024",
  "65C8K": "tcl-c8k-2025",
  "TCL 55C7K": "tcl-c7k-2025",
  "65U8Q": "hisense-u8q-2025",
  "65U8Q TUK": "hisense-u8q-2025",
  "55E7QTUK": "hisense-e7q-2025",
  "65U7Q PRO": "hisense-u7q-pro-2025",
  "OLED65G45LW.AEK": "lg-g4-2024",
  "OLED55B56LA": "lg-b5-2025",
  "QE55Q60DAUXXU": "samsung-q60d-2024",
  "QE65Q7FAAUXZT": "samsung-q7f-2025",
  "QE55Q7F2AUXXU": "samsung-q7f-2025",
  "65U7NQTUK": "hisense-u7n-2024",
  "65U8NQTUK": "hisense-u8n-2024",
  "55A6QTUK": "hisense-a6q-2025",
  "Xiaomi TV S Mini LED 65 2025": "xiaomi-tv-s-mini-led-2025",
  "L75MA-SPLEU": "xiaomi-tv-s-mini-led-2025",
};
const CLOSE = {
  "65C855K": "tcl-c855-2024",
  "OLED55C5PUA": "lg-c5-2025",           // American number
  "QN65S90FAFXZA": "samsung-s90f-2025",
  "UN55U8000FFXZA": "samsung-u8000f-2025",
  "55S95F": "samsung-s95f-2025",
  "K-75S3": "sony-bravia-3-2024",
  "K-65XR50": "sony-bravia-5-2025",
  "K-77XR80M2": "sony-bravia-8-ii-2025", // a size that is not listed: II, not the older BRAVIA 8
  "65U7QTUK PRO": "hisense-u7q-pro-2025",
  "85U8Q": "hisense-u8q-2025",
  "LG C5": "lg-c5-2025",
  "LG G4": "lg-g4-2024",
  "QN55Q60DAFXZA": "samsung-q60d-2024",
  "65U7N": "hisense-u7n-2024",
  "Hisense U8N": "hisense-u8n-2024",
  "Xiaomi S Mini LED 2025": "xiaomi-tv-s-mini-led-2025",
};
const NONE = [
  "K-65XR70M2",                          // BRAVIA 7 II
  "65U8QG", "55U8QF", "Hisense U8QG",    // American and older sets
  "55E7Q PRO", "55E7QTUK PRO", "Hisense 65E7Q PRO",
  "UN55TU8000FXZA", "UN55CU8000FXZA",    // older Samsungs whose number contains U8000F
  "65C7K PRO", "QE55QN85F", "XR-50X90J", "43S325", "65U7Q", "C5",
  "QE55Q7FAMTXXU", "QE55Q7FNATXXU",      // the Q7F of 2017 and 2018
  "55A6QG", "Xiaomi TV S Pro Mini LED 55 2026", "OLED55B46LA",
];

for (const index of ["assets/tvs.json", "it/assets/tvs.json"]) {
  const tvs = JSON.parse(read(index));
  const find = (typed) => {
    const hit = findModel(tvs, typed);
    return hit && { page: hit.tv.url.split("/")[1], exact: hit.exact };
  };
  test(`${index}: exact models`, () => {
    for (const [typed, page] of Object.entries(EXACT)) assert.deepEqual(find(typed), { page, exact: true }, typed);
  });
  test(`${index}: similar models`, () => {
    for (const [typed, page] of Object.entries(CLOSE)) assert.deepEqual(find(typed), { page, exact: false }, typed);
  });
  test(`${index}: TVs without a page`, () => {
    for (const typed of NONE) assert.equal(find(typed), null, typed);
  });
  test(`${index}: every listed model finds its own page`, () => {
    for (const tv of tvs) for (const model of tv.models) assert.equal(findModel(tvs, model).tv.url, tv.url, model);
  });
}
