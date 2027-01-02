/* Room planner: screen size, distance, height and speakers in your own room, drawn to scale.
   Pages hold <div data-room-planner></div> (picture first) or data-room-planner="sound" (speakers first).
   Everything is computed here in meters; the formulas are those of tools/charts/room.py and speakers.py.
   Written for TV browsers from 2018 on: ES5 only. */
(function () {
  "use strict";
  /* ---------- Geometry (no page needed: tools/test_planner.mjs runs this part) ---------- */
  var G = (function () {
    var RAD = Math.PI / 180, COLUMNS = { hd: 1920, "4k": 3840, "8k": 7680 };
    var SIZES = [32, 40, 43, 48, 50, 55, 65, 75, 77, 83, 85, 98, 100, 115];
    var FRONT = [22, 30], WIDE = [50, 70], SURROUND = [100, 120], SIDE = [90, 110], REAR = [135, 150];
    var TOP = { front: [30, 55], middle: [65, 100], center: [70, 110], rear: [30, 55] };   // elevation; rear measured from behind
    var CLOSE = 0.9;                       // m, the least distance from an upfiring speaker to the listener (Dolby)
    var WALL = 0.25;                       // m, from a wall to the middle of a speaker
    var BEHIND = 1;                        // m of free space behind the seat for back speakers (our own rule of thumb)
    function tan(a) { return Math.tan(a * RAD); }
    function atan(x) { return Math.atan(x) / RAD; }
    function width(inches) { return inches * 0.0254 * 16 / Math.sqrt(337); }
    function height(inches) { return width(inches) * 9 / 16; }
    function angle(inches, distance) { return 2 * atan(width(inches) / 2 / distance); }
    function distanceFor(inches, degrees) { return width(inches) / 2 / tan(degrees / 2); }
    function ppd(inches, distance, res) { return 1 / atan(width(inches) / COLUMNS[res] / distance); }
    function bestSize(distance, degrees) {
      return SIZES.reduce(function (a, b) { return Math.abs(angle(b, distance) - degrees) < Math.abs(angle(a, distance) - degrees) ? b : a; });
    }
    function tilt(s) { return atan((s.bottom + height(s.size) / 2 - s.eye) / s.dist); }
    function centered(s) { return Math.max(0, s.eye - height(s.size) / 2); }
    function parts(layout) { return /^\d/.test(layout) ? layout.split(".").map(Number).concat(0).slice(0, 3) : null; }

    /* Speakers of a layout in this room. x: meters right of the center, y: from the screen wall, z: height.
       Each pair is listed once (its right speaker); "angle" is what you get, "range" what Dolby asks for, "ok" compares them. */
    function speakers(s) {
      var n = parts(s.layout), out = [], half = s.w / 2 - 0.15, ear = s.eye, x, y, a;
      if (!n) return out;
      function off(a, range) { return a < range[0] - 0.5 ? -1 : a > range[1] + 0.5 ? 1 : 0; }   // half a degree of tolerance everywhere
      function add(id, kind, x, y, z, angle, range, why) {
        out.push({ id: id, kind: kind, x: x, y: y, z: z, angle: angle, range: range, pair: x !== 0,
          ok: !range || !off(angle, range), why: why || "" });
      }
      if (n[0] !== 2) add("C", "front", 0, WALL, s.bottom >= 0.3 ? s.bottom - 0.12 : Math.min(s.h - 0.1, s.bottom + height(s.size) + 0.12), 0, null);
      var reach = s.dist - WALL;                           // from the line of the front speakers to your eyes
      x = Math.min(half, Math.max(reach * tan(30), 0.3));
      var beside = width(s.size) / 2 + 0.15;               // a speaker in front of the screen would hide it
      if (x < beside) x = Math.min(half, beside);
      a = atan(x / reach);
      add("LR", "front", x, WALL, ear, a, FRONT, half < beside ? "noside" : ["narrow", "", "near"][off(a, FRONT) + 1]);
      if (half < beside) out[out.length - 1].ok = false;
      var front = x;
      if (n[0] >= 9) { x = Math.min(half, 2.3); y = s.dist - x / tan(60); if (y < WALL + 0.5) { y = WALL + 0.5; }
        a = atan(x / (s.dist - y)); add("W", "around", x, y, ear, a, WIDE, ["narrow", "", "near"][off(a, WIDE) + 1]); }
      if (n[0] >= 5) {
        var rear = n[0] >= 7, want = rear ? 100 : 110, range = rear ? SIDE : SURROUND;
        x = Math.min(half, 2.3);
        y = Math.min(s.d - 0.15, s.dist + x * tan(want - 90));
        a = 90 + atan((y - s.dist) / x);
        add("S", "around", x, y, ear, a, range, off(a, range) < 0 ? "wall" : "");
      }
      if (n[0] >= 7) {
        var back = Math.min(s.d - 0.15 - s.dist, 2, Math.max(BEHIND, half / tan(180 - 142)));
        x = Math.min(half, Math.max(back, 0.1) * tan(180 - 142));
        a = 180 - atan(x / Math.max(back, 0.01));
        add("B", "around", x, s.dist + back, ear, a, REAR, s.d - s.dist < BEHIND - 0.001 ? "behind" : "");
        if (s.d - s.dist < BEHIND - 0.001) out[out.length - 1].ok = false;
      }
      if (n[2]) {
        var rise = s.h - ear, rows = { 2: [["T", "middle", 80]], 4: [["TF", "front", 45], ["TR", "rear", 45]], 6: [["TF", "front", 45], ["TM", "center", 90], ["TR", "rear", 45]] }[n[2]];
        if (s.top === "up" && n[2] < 6) {
          rows.forEach(function (r) {
            var far = r[1] === "rear" ? out.filter(function (p) { return p.id === (n[0] >= 7 ? "B" : "S"); })[0] : null, z = Math.min(ear + 0.2, s.h / 2), up = s.h - z, d = far ? Math.sqrt(far.x * far.x + Math.pow(far.y - s.dist, 2)) : Math.sqrt(front * front + reach * reach);
            add(r[0] + "U", "top", far ? far.x : front, far ? far.y : WALL, z, atan((up + rise) / d), null);
            var it = out[out.length - 1];
            var part = up / (up + rise);                     // the ceiling works as a mirror
            it.bounce = { x: it.x * (1 - part), y: it.y + (s.dist - it.y) * part, path: Math.sqrt(d * d + Math.pow(up + rise, 2)) };
            it.ok = s.h >= 2.3 && s.h <= 4.3 && d >= CLOSE; it.why = it.ok ? (s.h > 3.66 ? "high" : "") : s.h < 2.3 ? "low" : s.h > 4.3 ? "toohigh" : "upnear";
          });
        } else {
          rows.forEach(function (r) {
            var along = r[2] === 90 ? 0 : rise / tan(r[2]), behind = r[1] === "rear";
            y = behind ? Math.min(s.d - 0.2, s.dist + along) : Math.max(0.2, s.dist - along);
            a = y === s.dist ? 90 : atan(rise / Math.abs(y - s.dist));
            add(r[0], "top", front, y, s.h, a, TOP[r[1]], ["low", s.h > 3 * ear ? "far" : s.h < 2 * ear ? "lowish" : "", behind ? "wall" : "near"][off(a, TOP[r[1]]) + 1]);
          });
        }
      }
      return out;
    }
    return { SIZES: SIZES, BEHIND: BEHIND, width: width, height: height, angle: angle, distanceFor: distanceFor, ppd: ppd, bestSize: bestSize,
      tilt: tilt, centered: centered, parts: parts, speakers: speakers, tan: tan, atan: atan };
  })();
  /* ---------- End of the geometry ---------- */

  var IT = document.documentElement.lang === "it";
  var T = IT ? {
    tv: "TV e posto", room: "Stanza e diffusori", size: "Dimensione della TV", res: "Risoluzione del video", dist: "Distanza dagli occhi", bottom: "Bordo inferiore da terra",
    eye: "Altezza degli occhi, da seduto", w: "Larghezza della stanza", d: "Profondità della stanza", h: "Altezza del soffitto", layout: "Diffusori", top: "Diffusori d'altezza",
    tvs: "Solo la TV", bar: "Soundbar", ceil: "Nel soffitto", up: "Rivolti in alto", unit: "Misure", m: "Metri", ft: "Piedi", less: "Meno", more: "Più", reset: "Ricomincia",
    bestDist: "Distanza ideale per questa TV", bestTv: "TV ideale per questa distanza", bestH: "Centra all'altezza degli occhi",
    views: { top: "Dall'alto", side: "Di lato", room: "3D", seat: "Dal tuo posto" }, view: "Vista", mirror: "Mostra la zona riflessa", left: "Ruota a sinistra", right: "Ruota a destra",
    picture: "Immagine", sound: "Suono", fills: "Lo schermo occupa", ofview: "della tua vista", sharp: "Nitidezza", ppd: "pixel per grado", height: "Altezza", seats: "Posti sul divano",
    drag: "Trascina per girare la stanza.", you: "Tu", inputs: "I tuoi dati", cinema: "zona cinema", mirrored: "riflessa nello schermo", wall: "dalla parete della TV", center: "dal centro", high: "di altezza",
    fillsIs: ["Piccolo per i film: avvicinati o scegli una TV più grande.", "Un po' piccolo per i film, comodo per tutto il resto.", "Zona cinema.", "Molto coinvolgente, come nelle prime file.", "Troppo vicino per la maggior parte delle persone."],
    sharp8: "I singoli pixel si possono vedere: siediti più lontano.", sharpIs: ["I singoli pixel si possono vedere: meglio un video a risoluzione più alta, o sederti più lontano.", "Nitido secondo la regola comune (60). Chi ha la vista acuta può notare ancora qualcosa in più.", "Più dettaglio di quanto distingue l'occhio medio (94)."],
    gain: ["Da qui il 4K si distingue bene dall'HD.", "Da qui il 4K si distingue poco dall'HD.", "Da qui 4K e HD sembrano uguali."],
    heightIs: ["Il centro dello schermo è dove guardi.", "Entro i 15° consigliati.", "Oltre i 15° consigliati: abbassa la TV, o almeno inclinala verso di te."], ideal: "Ideale: bordo inferiore a ", above: " sopra gli occhi", below: " sotto gli occhi", level: "All'altezza degli occhi",
    seatsIs: "I posti entro 30° dal centro vedono bene: ", each: " per lato.", outside: "La stanza è più corta della distanza scelta.", noWall: "TV più larga o più alta della parete.", noCeil: "La TV supera il soffitto: abbassala.", tight: "Hai la testa quasi contro la parete dietro: sposta un po' avanti il divano.",
    sofa: ["Divano contro la parete: bassi più forti e nessuno spazio per i diffusori posteriori.", "dietro di te"],
    names: { C: "Centrale", LR: "Sinistro e destro", W: "Wide", S: "Surround", B: "Surround posteriori", T: "In alto", TF: "In alto, davanti", TM: "In alto, al centro", TR: "In alto, dietro", TFU: "Rivolti in alto, davanti", TU: "Rivolti in alto", TRU: "Rivolti in alto, dietro" },
    who: "Diffusore", angle: "Angolo", where: "Dove", asks: "Dolby", itu: ", ITU da 100°", fine: "Va bene", check: "Da rivedere", under: "sotto lo schermo, al centro", over: "sopra lo schermo, al centro", onwall: "accanto alla TV", beside: "di fianco a te", back: " dietro di te", ahead: " davanti a te", ceiling: "nel soffitto", bounce: "rimbalzo, percorso ",
    why: { narrow: "La stanza è stretta per questa distanza: avvicina il divano.", near: "Sei molto vicino: allontana il divano, se puoi.", wall: "La parete dietro è troppo vicina: sposta avanti il divano.", behind: "Serve almeno {1} libero dietro di te: meglio un 5.1.", noside: "La TV non lascia spazio ai lati.", both: "La stanza è troppo corta per questa disposizione e questa TV: scegli una TV più piccola o meno diffusori.", upnear: "Troppo vicino a te per il rimbalzo: serve almeno {0.9}.", lowish: "Soffitto basso: meglio se è almeno il doppio dell'altezza delle orecchie.", far: "Soffitto alto: meglio se non supera il triplo dell'altezza delle orecchie.", low: "Soffitto troppo basso.", toohigh: "Soffitto troppo alto per il rimbalzo (massimo {4.3}).", high: "Soffitto alto: il rimbalzo funziona meglio sotto {3.66}." },
    noSound: { tv: "Con la sola TV i dialoghi e gli effetti arrivano dagli stessi due piccoli altoparlanti. Scegli una disposizione per vedere dove vanno i diffusori.", bar: "Mettila subito sotto lo schermo, centrata, senza niente davanti o sopra." },
    sub: "Subwoofer: parti da un angolo davanti e prova altri posti.", allFit: "Tutti i diffusori ci stanno, agli angoli di riferimento.", someFit: "Qualcosa non ci sta: guarda le righe segnate."
  } : {
    tv: "TV and seat", room: "Room and speakers", size: "TV size", res: "Video resolution", dist: "Distance from your eyes", bottom: "Bottom edge from the floor",
    eye: "Eye height, seated", w: "Room width", d: "Room depth", h: "Ceiling height", layout: "Speakers", top: "Height speakers",
    tvs: "TV only", bar: "Soundbar", ceil: "In the ceiling", up: "Upfiring", unit: "Units", m: "Meters", ft: "Feet", less: "Less", more: "More", reset: "Start again",
    bestDist: "Best distance for this TV", bestTv: "Best TV for this distance", bestH: "Center at eye height",
    views: { top: "From above", side: "From the side", room: "3D", seat: "From your seat" }, view: "View", mirror: "Show the mirrored area", left: "Turn left", right: "Turn right",
    picture: "Picture", sound: "Sound", fills: "The screen fills", ofview: "of your view", sharp: "Sharpness", ppd: "pixels per degree", height: "Height", seats: "Seats on the sofa",
    drag: "Drag to turn the room.", you: "You", inputs: "Your data", cinema: "cinema range", mirrored: "mirrored in the screen", wall: "from the TV wall", center: "from the center", high: "high",
    fillsIs: ["Small for films: sit closer or choose a bigger TV.", "A little small for films, comfortable for everything else.", "Cinema range.", "Very immersive, like the front rows.", "Too close for most people."],
    sharp8: "Single pixels can be visible: sit farther away.", sharpIs: ["Single pixels can be visible: use higher-resolution video or sit farther away.", "Sharp by the usual rule (60). People with keen eyes may still see a little more.", "More detail than the average eye can see (94)."],
    gain: ["From here 4K is clearly better than HD.", "From here 4K is only a little better than HD.", "From here 4K and HD look the same."],
    heightIs: ["The center of the screen is where you look.", "Within the recommended 15°.", "Beyond the recommended 15°: lower the TV, or at least tilt it toward you."], ideal: "Ideal: bottom edge at ", above: " above your eyes", below: " below your eyes", level: "At eye height",
    seatsIs: "Seats within 30° of the center see well: ", each: " to each side.", outside: "The room is shorter than the distance you chose.", noWall: "The TV is wider or taller than the wall.", noCeil: "The TV goes above the ceiling: lower it.", tight: "Your head is almost against the wall behind: move the sofa forward a little.",
    sofa: ["Sofa against the wall: stronger bass and no space for back speakers.", "behind you"],
    names: { C: "Center", LR: "Left and right", W: "Wide", S: "Surround", B: "Back surround", T: "Above", TF: "Above, front", TM: "Above, middle", TR: "Above, rear", TFU: "Upfiring, front", TU: "Upfiring", TRU: "Upfiring, rear" },
    who: "Speaker", angle: "Angle", where: "Where", asks: "Dolby", itu: ", ITU from 100°", fine: "Fits", check: "Check", under: "below the screen, centered", over: "above the screen, centered", onwall: "beside the TV", beside: "beside you", back: " behind you", ahead: " in front of you", ceiling: "in the ceiling", bounce: "bounce, path ",
    why: { narrow: "The room is narrow for this distance: move the sofa closer.", near: "You are very close: move the sofa back if you can.", wall: "The wall behind is too close: move the sofa forward.", behind: "Needs at least {1} free behind you: 5.1 is the better choice.", noside: "The TV leaves no space beside it.", both: "The room is too short for this layout and TV: choose a smaller TV or fewer speakers.", upnear: "Too close to you for the bounce: it needs at least {0.9}.", lowish: "Low ceiling: better if it is at least twice the height of your ears.", far: "High ceiling: better if it is at most three times the height of your ears.", low: "The ceiling is too low.", toohigh: "The ceiling is too high for the bounce ({4.3} at most).", high: "High ceiling: the bounce works best below {3.66}." },
    noSound: { tv: "With the TV alone, dialogue and effects come from the same two small speakers. Choose a layout to see where the speakers go.", bar: "Put it just below the screen, centered, with nothing in front of it or above it." },
    sub: "Subwoofer: start in a front corner and try other places.", allFit: "All the speakers fit, at the reference angles.", someFit: "Something does not fit: see the marked rows."
  };
  T.names2 = { tv: T.tvs, bar: T.bar };
  var LAYOUTS = ["tv", "bar", "2.1", "3.1", "5.1", "7.1", "5.1.2", "5.1.4", "7.1.4", "9.1.6"];
  var TAGS = { C: ["C", "C"], LR: ["L", "R"], W: ["Lw", "Rw"], S: ["Ls", "Rs"], B: ["Lb", "Rb"] };
  var RANGES = { dist: [0.8, 6, 0.1], bottom: [0, 1.9, 0.05], eye: [0.8, 1.6, 0.05], w: [2, 9, 0.1], d: [2, 10, 0.1], h: [2, 4.5, 0.05] };
  var KEY = "hc-room", s, root, refs;

  function defaults(mode) {
    return { size: 65, res: "4k", dist: 2.7, bottom: 0.75, eye: 1.15, w: 4.6, d: 5.2, h: 2.5, layout: mode === "sound" ? "5.1.2" : "tv", top: "ceiling", unit: "m", view: "top", mirror: false, yaw: 24 };
  }
  function load(mode) {
    var out = defaults(mode), saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { /* storage blocked */ }
    Object.keys(out).forEach(function (k) { if (typeof saved[k] === typeof out[k]) out[k] = saved[k]; });
    Object.keys(RANGES).forEach(function (k) { out[k] = clamp(out[k], RANGES[k][0], RANGES[k][1]); });
    if (G.SIZES.indexOf(out.size) < 0) out.size = 65;
    if (LAYOUTS.indexOf(out.layout) < 0) out.layout = "tv";
    if (!{ hd: 1, "4k": 1, "8k": 1 }[out.res]) out.res = "4k";
    if (!T.views[out.view]) out.view = "top";
    if (mode === "sound" && out.layout === "tv") out.layout = "5.1.2";      // this page is about speakers
    return out;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* storage blocked */ } }
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }
  function num(v, digits) { var t = v.toFixed(digits); return IT ? t.replace(".", ",") : t; }
  function len(v) {
    if (s.unit === "m") return num(v, 2) + " m";
    var inches = Math.round(v / 0.0254);
    return Math.floor(inches / 12) + " ft " + inches % 12 + " in";
  }
  function why(key) {                      // distances inside a sentence, in the chosen unit
    return T.why[key].replace(/\{([\d.]+)\}/, function (all, v) { return s.unit === "m" ? num(Number(v), (v.split(".")[1] || "").length) + " m" : len(Number(v)); });
  }
  function rear() { return s.d < s.dist ? 0.52 : clamp(s.d - s.dist, 0.14, 0.52); }   // the back of the sofa stays inside the room
  function node(tag, props, children) {
    var n = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) { if (k in n) n[k] = props[k]; else n.setAttribute(k, props[k]); });
    (children || []).forEach(function (c) { n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }

  /* ---------- Drawing helpers: SVG as text ---------- */
  function f(v) { return Math.round(v * 10) / 10; }
  function pts(list) { return list.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" "); }
  function poly(list, cls) { return '<polygon class="' + cls + '" points="' + pts(list) + '"/>'; }
  function line(list, cls) { return '<polyline class="' + cls + '" points="' + pts(list) + '"/>'; }
  function rect(x, y, w, h, cls, r) { return '<rect class="' + cls + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '" rx="' + (r || 0) + '"/>'; }
  function circle(x, y, r, cls) { return '<circle class="' + cls + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function text(x, y, t, cls, anchor) { return '<text class="' + (cls || "") + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + t + "</text>"; }
  function svg(w, h, body, label) { return '<svg viewBox="0 0 ' + w + " " + h + '" role="img" aria-label="' + label.replace(/"/g, "&quot;") + '">' + body + "</svg>"; }
  function each(list, draw) {              // both speakers of every pair
    list.forEach(function (p) { if (p.pair) draw(p, -1, 0); draw(p, 1, 1); });
  }
  function soundbar() { return s.layout === "bar"; }
  function hasSub() { return /^\d/.test(s.layout); }

  function topView(list) {
    var W = 600, H = 430, px = Math.min((W - 40) / s.w, (H - 46) / Math.max(s.d, s.dist + 0.5)), cx = W / 2, y0 = 30, half = s.w * px / 2, tvw = G.width(s.size) * px / 2;
    var ey = y0 + s.dist * px, P = function (x, y) { return [cx + x * px, y0 + y * px]; }, b = "";
    b += rect(cx - half, y0, half * 2, s.d * px, "hr-floor", 3);
    var near = G.distanceFor(s.size, 40), far = Math.min(G.distanceFor(s.size, 30), s.d), k = Math.min(G.tan(30), s.w / 2 / Math.max(far, 0.1));
    if (near < s.d) b += poly([P(-near * k, near), P(near * k, near), P(far * k, far), P(-far * k, far)], "hr-good") + rect(20, 6, 14, 13, "hr-good hr-key", 2) + text(40, 18, T.cinema + " (30–40°)", "", "start");
    if (s.mirror && s.dist < s.d) {
      var m = G.width(s.size) / 2 * (1 + s.d / s.dist), edge = Math.min(m, s.w / 2), yEdge = Math.min(s.d, (s.w / G.width(s.size) - 1) * s.dist);
      b += poly([P(-G.width(s.size) / 2, 0), P(G.width(s.size) / 2, 0), P(edge, yEdge), P(edge, s.d), P(-edge, s.d), P(-edge, yEdge)], "hr-mirror") + rect(330, 6, 14, 13, "hr-mirror hr-key", 2) + text(350, 18, T.mirrored, "", "start");
    }
    b += poly([P(0, s.dist), [cx - tvw, y0 + 4], [cx + tvw, y0 + 4]], "hr-view");
    b += rect(cx - tvw, y0, tvw * 2, 5, "hr-ink", 1);
    var sw = Math.min(2, s.w - 0.3) * px;
    b += rect(cx - sw / 2, ey - 0.45 * px, sw, (0.45 + rear()) * px, "hr-sofa", 6) + rect(cx - sw / 2, ey + (rear() - 0.25) * px, sw, 0.25 * px, "hr-sofa2", 5);
    if (soundbar()) b += rect(cx - Math.min(tvw, 0.55 * px), y0 + 8, Math.min(tvw * 2, 1.1 * px), 7, "hr-front", 3);
    if (hasSub()) b += rect(cx - half + 5, y0 + (half - list.filter(function (p) { return p.id === "LR"; })[0].x * px < 36 ? Math.max(32, 0.5 * px) : 5), 15, 15, "hr-sub", 3);
    each(list, function (p, side, i) {
      var x = cx + side * p.x * px, y = y0 + p.y * px;
      if (p.kind === "top") b += p.bounce ? circle(x, y - 12, 4, "hr-top") : circle(x, y, 7, "hr-top" + (p.ok ? "" : " hr-bad"));
      else { x = clamp(x, cx - half + 13, cx + half - 13); y = Math.max(y, y0 + 16); b += rect(x - 13, y - 9, 26, 18, (p.kind === "front" ? "hr-front" : "hr-around") + (p.ok ? "" : " hr-bad"), 4) + text(x, y + 4.5, TAGS[p.id][i], "hr-on" + (p.kind === "front" ? "1" : "2")); }
    });
    b += circle(cx, ey, 7, "hr-ink") + text(cx, ey + 25, T.you, "hr-strong");
    b += text(cx + 10, y0 + s.dist * px / 2, len(s.dist), "hr-strong", "start") + line([[cx, y0 + 8], [cx, ey - 9]], "hr-dash");
    return svg(W, H, b, T.views.top);
  }

  function person(x, floor, px) {          // the seated person of the other figures
    var k = px / 100, y = function (m) { return floor - m * px; }, e = s.eye, r = Math.max(30, rear() * 100 + 6);
    return rect(x - 34 * k, y(0.42), (34 + r) * k, 42 * k, "hr-sofa", 6 * k) + rect(x + (r - 26) * k, y(0.88), 26 * k, 88 * k, "hr-sofa", 8 * k) +
      '<polyline class="hr-body" stroke-width="' + f(13 * k) + '" points="' + pts([[x + 16 * k, y(e - 0.17)], [x + 22 * k, y(0.5)], [x - 28 * k, y(0.5)], [x - 30 * k, y(0.03)]]) + '"/>' + circle(x + 11 * k, y(e), 12 * k, "hr-sub");
  }
  function sideView(list) {
    var W = 600, depth = Math.max(s.d, s.dist + 0.6), px = Math.min((W - 40) / depth, 330 / s.h), x0 = (W - depth * px) / 2, top = 26, floor = top + s.h * px, H = Math.ceil(floor + 20);
    var ex = x0 + s.dist * px, ey = floor - s.eye * px, tvh = G.height(s.size), c = s.bottom + tvh / 2, b = "", t = G.tilt(s), r = s.dist * G.tan(15);
    b += poly([[ex, ey], [x0 + 4, clamp(floor - (s.eye + r) * px, top, floor)], [x0 + 4, clamp(floor - (s.eye - r) * px, top, floor)]], "hr-good");
    b += rect(x0, floor, s.d * px, 5, "hr-sofa2") + rect(x0, top - 5, s.d * px, 5, "hr-sofa2") + rect(x0 - 5, top - 5, 5, s.h * px + 10, "hr-sofa2") + rect(x0 + s.d * px, top - 5, 5, s.h * px + 10, "hr-sofa2");
    b += rect(x0 + 4, clamp(floor - (s.bottom + tvh) * px, top, floor), 7, tvh * px, "hr-ink", 1);
    b += person(ex, floor, px);
    b += line([[x0 + 12, floor - c * px], [ex, ey]], Math.round(Math.abs(t)) > 15 ? "hr-line hr-warn" : "hr-line") + line([[x0 + 12, ey], [ex, ey]], "hr-dash");
    list.forEach(function (p) {
      var x = x0 + p.y * px, y = floor - p.z * px;
      if (p.bounce) b += line([[x, y], [x0 + p.bounce.y * px, top], [ex, ey]], "hr-line hr-topline") + rect(x - 8, y - 3, 16, 7, "hr-top", 2);
      else if (p.kind === "top") b += line([[x, top + 6], [ex, ey]], "hr-line hr-topline") + rect(x - 12, top, 24, 7, "hr-top" + (p.ok ? "" : " hr-bad"), 2);
      else if (p.id !== "C") b += rect(x - 7, y - 11, 14, 22, (p.kind === "front" ? "hr-front" : "hr-around") + (p.ok ? "" : " hr-bad"), 3) + rect(x - 1, y + 11, 2, floor - y - 11, "hr-sub");
    });
    if (soundbar()) b += rect(x0 + 6, floor - (s.bottom - 0.05) * px, 12, 7, "hr-front", 2);
    b += text(x0 + 36, floor - c * px - 9, !Math.round(t) ? T.level : num(Math.abs(t), 0) + "°" + (t > 0 ? T.above : T.below), "hr-strong", "start");
    b += text(x0 + 36, floor - 8, len(s.bottom), "hr-mute", "start") + line([[x0 + 16, floor], [x0 + 16, floor - s.bottom * px]], "hr-dash");
    return svg(W, H, b, T.views.side);
  }

  /* Perspective. x right, y into the room, z up; the camera looks from eye to target. */
  function camera(eye, target, cx, cy, focal) {
    var v = target.map(function (t, i) { return t - eye[i]; }), n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]);
    v = v.map(function (c) { return c / n; });
    n = Math.sqrt(v[0] * v[0] + v[1] * v[1]);
    var r = [-v[1] / n, v[0] / n, 0];                 // y runs toward the sofa, so this is the viewer's right
    var u = [v[1] * r[2] - v[2] * r[1], v[2] * r[0] - v[0] * r[2], v[0] * r[1] - v[1] * r[0]];
    function dot(p, a) { return (p[0] - eye[0]) * a[0] + (p[1] - eye[1]) * a[1] + (p[2] - eye[2]) * a[2]; }
    var cam = function (p) { var k = focal / Math.max(0.05, dot(p, v)); return [cx + k * dot(p, r), cy - k * dot(p, u)]; };
    cam.depth = function (p) { return dot(p, v); };
    cam.eye = eye;
    return cam;
  }
  function solid(cam, a, b, cls) {
    var x0 = a[0], y0 = a[1], z0 = a[2], x1 = b[0], y1 = b[1], z1 = b[2], e = cam.eye, out = "";
    function face(show, shade, list) { if (show) { list = list.map(cam); out += poly(list, cls) + (shade ? poly(list, "hr-shade" + shade) : ""); } }
    face(e[2] > z1, 0, [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]);
    face(e[2] < z0, 3, [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]]);
    face(e[1] > y1, 1, [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]]);
    face(e[1] < y0, 1, [[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]]);
    face(e[0] > x1, 2, [[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]]);
    face(e[0] < x0, 2, [[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]]);
    return out;
  }
  function boxes(list, seat) {             // everything that stands in the room, as [corner, corner, class]
    var out = [], tw = G.width(s.size) / 2, e = s.dist, sofa = Math.min(1, s.w / 2 - 0.2);
    if (s.bottom > 0.35) out.push([[-0.8, 0.05, 0], [0.8, 0.42, Math.min(0.38, s.bottom - 0.2)], "hr-sofa2"]);
    if (soundbar()) out.push([[-Math.min(tw, 0.55), 0.1, Math.max(0, s.bottom - 0.14)], [Math.min(tw, 0.55), 0.24, Math.max(0.06, s.bottom - 0.07)], "hr-front"]);
    if (hasSub()) { var back = s.w / 2 - 0.6 < list.filter(function (p) { return p.id === "LR"; })[0].x ? 0.45 : 0; out.push([[-s.w / 2 + 0.08, 0.08 + back, 0], [-s.w / 2 + 0.43, 0.43 + back, 0.4], "hr-sub"]); }
    if (!seat) out.push([[-sofa, e - 0.35, 0], [sofa, e + rear() - 0.17, 0.42], "hr-sofa2"], [[-sofa, e + rear() - 0.22, 0], [sofa, e + rear(), 0.85], "hr-sub"],
      [[-sofa - 0.17, e - 0.35, 0], [-sofa, e + rear(), 0.6], "hr-sub"], [[sofa, e - 0.35, 0], [sofa + 0.17, e + rear(), 0.6], "hr-sub"], [[-0.19, e - 0.1, 0.42], [0.19, e + Math.min(0.2, rear() - 0.05), s.eye - 0.2], "hr-ink"]);
    each(list, function (p, side) {
      var x = side * p.x, g = 0.12, bad = p.ok ? "" : " hr-bad";
      if (p.id === "C") out.push([[-0.28, 0.1, p.z - 0.09], [0.28, 0.34, p.z + 0.09], "hr-front"]);
      else if (p.bounce) out.push([[x - g, p.y - g, p.z - 0.05], [x + g, p.y + g, p.z + 0.06], "hr-top" + bad]);
      else if (p.kind !== "top") out.push([[x - 0.02, p.y - 0.02, 0], [x + 0.02, p.y + 0.02, p.z - 0.2], "hr-sub"], [[x - g, p.y - g, p.z - 0.2], [x + g, p.y + g, p.z + 0.15], (p.kind === "front" ? "hr-front" : "hr-around") + bad]);
      else out.push([[x - 0.17, p.y - 0.17, s.h - 0.07], [x + 0.17, p.y + 0.17, s.h], "hr-top" + bad]);
    });
    return out;
  }
  function paint(cam, things) {
    return things.map(function (t) { return { far: cam.depth([0, 1, 2].map(function (i) { return (t[0][i] + t[1][i]) / 2; })), t: t }; })
      .sort(function (a, b) { return b.far - a.far; }).map(function (o) { return o.far > 0.3 ? solid(cam, o.t[0], o.t[1], o.t[2]) : ""; }).join("");
  }
  function screen(cam) {
    var w = G.width(s.size) / 2, h = G.height(s.size);
    return poly([[-w, 0.03, s.bottom], [w, 0.03, s.bottom], [w, 0.03, s.bottom + h], [-w, 0.03, s.bottom + h]].map(cam), "hr-screen");
  }
  function roomView(list) {
    var W = 600, H = 400, w = s.w / 2, d = Math.max(s.d, s.dist + 0.6), R = Math.max(s.w, d) * 1.75, a = s.yaw * Math.PI / 180;
    var eye = [R * Math.sin(a), d / 2 + R * Math.cos(a), s.h + R * 0.42], target = [0, d / 2, s.h * 0.35], cam = camera(eye, target, 0, 0, 1), xs = [], ys = [];
    [-w, w].forEach(function (x) { [0, d].forEach(function (y) { [0, s.h].forEach(function (z) { var p = cam([x, y, z]); xs.push(p[0]); ys.push(p[1]); }); }); });
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys), k = Math.min((W - 30) / (x1 - x0), (H - 30) / (y1 - y0));
    cam = camera(eye, target, W / 2 - k * (x0 + x1) / 2, H / 2 - k * (y0 + y1) / 2, k);
    var b = poly([[-w, 0, 0], [w, 0, 0], [w, d, 0], [-w, d, 0]].map(cam), "hr-floor");
    /* Only the walls behind the scene are filled; the screen wall is always drawn. */
    b += poly([[-w, 0, 0], [w, 0, 0], [w, 0, s.h], [-w, 0, s.h]].map(cam), "hr-wall");
    if (eye[0] > -w) b += poly([[-w, 0, 0], [-w, d, 0], [-w, d, s.h], [-w, 0, s.h]].map(cam), "hr-wall");
    if (eye[0] < w) b += poly([[w, 0, 0], [w, d, 0], [w, d, s.h], [w, 0, s.h]].map(cam), "hr-wall");
    b += line([[-w, d, s.h], [-w, 0, s.h], [w, 0, s.h], [w, d, s.h], [-w, d, s.h]].map(cam), "hr-edge") + line([[-w, 0, 0], [-w, 0, s.h]].map(cam), "hr-edge") + line([[w, 0, 0], [w, 0, s.h]].map(cam), "hr-edge");
    var ear = [0, s.dist, s.eye], tv = G.width(s.size) / 2;
    b += screen(cam) + poly([ear, [-tv, 0.03, s.bottom + G.height(s.size) / 2], [tv, 0.03, s.bottom + G.height(s.size) / 2]].map(cam), "hr-view");
    b += paint(cam, boxes(list));
    var head = cam(ear);
    b += circle(head[0], head[1], 0.13 * k / cam.depth(ear), "hr-ink");
    each(list, function (p, side) {
      if (p.kind !== "top") return;
      var path = [[side * p.x, p.y, p.z]];
      if (p.bounce) path.push([side * p.bounce.x, p.bounce.y, s.h]);
      b += line(path.concat([ear]).map(cam), "hr-line hr-topline hr-thin");
    });
    return svg(W, H, b, T.views.room);
  }
  function seatView(list) {
    var W = 600, H = 360, w = s.w / 2, e = [0, s.dist, s.eye], focal = W / 2 / G.tan(42), cam = camera(e, [0, 0, s.eye], W / 2, H / 2 + 10, focal), n = s.dist - 0.35;
    var b = poly([[-w, 0, 0], [w, 0, 0], [w, n, 0], [-w, n, 0]].map(cam), "hr-floor") + poly([[-w, 0, 0], [w, 0, 0], [w, 0, s.h], [-w, 0, s.h]].map(cam), "hr-wall");
    b += line([[-w, n, 0], [-w, 0, 0], [w, 0, 0], [w, n, 0]].map(cam), "hr-edge") + line([[-w, n, s.h], [-w, 0, s.h], [w, 0, s.h], [w, n, s.h]].map(cam), "hr-edge") + line([[-w, 0, 0], [-w, 0, s.h]].map(cam), "hr-edge") + line([[w, 0, 0], [w, 0, s.h]].map(cam), "hr-edge");
    b += screen(cam) + paint(cam, boxes(list, true));
    var cy = cam([0, 0, s.bottom + G.height(s.size) / 2])[1];
    [30, 40].forEach(function (a) {
      var half = focal * G.tan(a / 2), hh = half * 9 / 16;
      b += '<rect class="hr-frame" x="' + f(W / 2 - half) + '" y="' + f(cy - hh) + '" width="' + f(2 * half) + '" height="' + f(2 * hh) + '"/>' + (a === 30 ? text(W / 2 - half + 5, cy - hh + 15, "30°", "hr-goodtext hr-light", "start") : text(W / 2 + half - 4, cy - hh - 5, "40°", "hr-goodtext", "end"));
    });
    b += text(W / 2, cy + 6, s.size + '″ · ' + num(G.angle(s.size, s.dist), 0) + "°", "hr-onscreen");
    return svg(W, H, b, T.views.seat);
  }

  /* ---------- Results ---------- */
  function gauge(value, lo, hi, good, marks) {
    var at = function (v) { return clamp((v - lo) / (hi - lo) * 100, 0, 100); };
    return '<div class="hr-gauge" aria-hidden="true"><i class="hr-gauge__good" style="left:' + f(at(good[0])) + "%;width:" + f(at(good[1]) - at(good[0])) + '%"></i>' +
      (marks || []).map(function (m) { return '<i class="hr-gauge__mark" style="left:' + f(at(m[0])) + '%"></i><span style="left:' + f(at(m[0])) + '%">' + m[1] + "</span>"; }).join("") + '<b style="left:' + f(at(value)) + '%"></b></div>';
  }
  function card(title, value, verdict, state, extra) {
    return '<div class="hr-card" data-state="' + state + '"><h4>' + title + "</h4><strong>" + value + "</strong>" + (extra || "") + "<p>" + verdict + "</p></div>";
  }
  function pictureResults() {
    /* Rounded once, so that the number and its verdict never disagree. */
    var a = Math.round(G.angle(s.size, s.dist)), p = Math.round(G.ppd(s.size, s.dist, s.res)), hd = Math.round(G.ppd(s.size, s.dist, "hd")), t = Math.round(G.tilt(s)), step = a < 25 ? 0 : a < 30 ? 1 : a <= 40 ? 2 : a <= 50 ? 3 : 4, tall = Math.abs(t);
    var out = card(T.fills, num(a, 0) + "° " + T.ofview, T.fillsIs[step], step === 2 ? "good" : step === 1 || step === 3 ? "fair" : "bad", gauge(a, 10, 60, [30, 40], [[30, "30°"], [40, "40°"]]));
    out += card(T.sharp, num(p, 0) + " " + T.ppd, (p < 60 && s.res === "8k" ? T.sharp8 : T.sharpIs[p < 60 ? 0 : p < 94 ? 1 : 2]) + " " + T.gain[hd < 60 ? 0 : hd < 94 ? 1 : 2], p < 60 ? "fair" : "good", gauge(p, 20, 180, [60, 180], [[60, "60"], [94, "94"]]));
    out += card(T.height, !tall ? T.level : num(tall, 0) + "°" + (t > 0 ? T.above : T.below), T.heightIs[tall < 3 ? 0 : tall <= 15 ? 1 : 2] + " " + T.ideal + len(G.centered(s)) + ".", tall <= 15 ? "good" : "bad", gauge(t, -25, 25, [-15, 15], [[-15, "−15°"], [15, "15°"]]));
    var wide = s.dist * G.tan(30), space = s.d - s.dist;
    out += card(T.seats, "± " + len(Math.min(wide, s.w / 2)), T.seatsIs + len(Math.min(wide, s.w / 2)) + T.each + (space >= 0 && space < 0.5 ? " " + T.sofa[0] : ""), space < 0 ? "bad" : "good");
    return out;
  }
  function soundResults(list) {
    if (s.dist > s.d) return "<p>" + T.outside + "</p>";
    if (!list.length) return "<p>" + T.noSound[s.layout] + "</p>";
    var bad = list.filter(function (p) { return !p.ok; }).length, has = function (key) { return list.some(function (p) { return p.why === key; }); };
    var squeezed = has("near") && (has("wall") || has("behind"));       // moving the sofa either way would not help
    var rows = list.map(function (p) {
      var side = p.y - s.dist, where;
      if (p.id === "C") where = p.z > s.bottom ? T.over : T.under;
      else {
        where = len(p.x) + " " + T.center;
        if (p.kind === "front" || (p.bounce && p.y < 0.5)) where += ", " + T.onwall;
        else where += ", " + (Math.abs(side) < 0.15 ? T.beside : len(Math.abs(side)) + (side > 0 ? T.back : T.ahead));
        where += p.kind === "top" ? (p.bounce ? "; " + T.bounce + len(p.bounce.path) : ", " + T.ceiling) : ", " + len(p.z) + " " + T.high;
      }
      return '<tr data-state="' + (p.ok ? "good" : "bad") + '"><th scope="row">' + T.names[p.id] + "</th><td>" + num(p.angle, 0) + "°" + (p.range ? " <small>(" + T.asks + " " + (p.range[0] === 100 ? "110–120°" + T.itu : p.range[0] + "–" + p.range[1] + "°") + ")</small>" : "") + "</td><td>" + where +
        (p.why ? "<br><em>" + why(squeezed && /^(near|wall|behind)$/.test(p.why) ? "both" : p.why) + "</em>" : "") + "</td><td>" + (p.ok ? T.fine : T.check) + "</td></tr>";
    }).join("");
    return '<p class="hr-sum" data-state="' + (bad ? "bad" : "good") + '">' + (bad ? T.someFit : T.allFit) + '</p><div class="hr-scroll"><table class="hr-table"><thead><tr><th>' + [T.who, T.angle, T.where, ""].join("</th><th>") + "</th></tr></thead><tbody>" + rows + "</tbody></table></div><p>" + T.sub + "</p>";
  }

  /* ---------- Page ---------- */
  function draw() {
    var list = G.speakers(s), warn = s.dist > s.d ? T.outside : G.width(s.size) > s.w || G.height(s.size) > s.h ? T.noWall : s.bottom + G.height(s.size) > s.h ? T.noCeil : s.d - s.dist < 0.3 ? T.tight : "";
    refs.stage.innerHTML = { top: topView, side: sideView, room: roomView, seat: seatView }[s.view](list);
    refs.stage.className = "hr-stage" + (s.view === "room" ? " hr-turn" : "");
    refs.warn.textContent = warn;
    refs.picture.innerHTML = pictureResults();
    refs.sound.innerHTML = soundResults(list);
    refs.turn.hidden = s.view !== "room";
    refs.mirror.hidden = s.view !== "top";
    refs.topField.hidden = !(G.parts(s.layout) || [])[2] || s.layout === "9.1.6";
    Object.keys(refs.views).forEach(function (k) { refs.views[k].setAttribute("aria-pressed", String(k === s.view)); });
    Object.keys(refs.units).forEach(function (k) { refs.units[k].setAttribute("aria-pressed", String(k === s.unit)); });
    Object.keys(refs.sliders).forEach(function (k) { var r = refs.sliders[k]; r.input.value = s[k]; r.input.setAttribute("aria-valuetext", len(s[k])); r.out.textContent = len(s[k]); });
    ["size", "res", "layout", "top"].forEach(function (k) { refs[k].value = String(s[k]); });
    refs.mirrorBox.checked = s.mirror;
    refs.print.textContent = T.inputs + ": " + s.size + "″, " + { hd: "HD", "4k": "4K", "8k": "8K" }[s.res] + "; " + ["dist", "bottom", "eye", "w", "d", "h"].map(function (k) { return T[k] + " " + len(s[k]); }).join("; ") + "; " + T.layout + ": " + (T.names2[s.layout] || s.layout) + ".";
  }
  var waiting = false;
  function change(key, value) {
    s[key] = value;
    if (waiting) return;
    waiting = true;
    requestAnimationFrame(function () { waiting = false; if (root && root.isConnected) { draw(); save(); } });
  }
  function button(label, act, cls) { var b = node("button", { type: "button", className: cls || "" }, [label]); b.addEventListener("click", act); return b; }
  function pick(key, options) {
    var id = "hr-" + key, select = node("select", { id: id }, options.map(function (o) { return node("option", { value: String(o[0]) }, [o[1]]); }));
    select.addEventListener("change", function () { change(key, key === "size" ? Number(select.value) : select.value); });
    refs[key] = select;
    return node("div", { className: "hr-field" }, [node("label", { htmlFor: id }, [T[key]]), select]);
  }
  function slide(key) {
    var r = RANGES[key], id = "hr-" + key, input = node("input", { id: id, type: "range", min: r[0], max: r[1], step: r[2] }), out = node("output", { htmlFor: id });
    function by(n) { return function () { change(key, clamp(Math.round((s[key] + n * r[2]) / r[2]) * r[2], r[0], r[1])); }; }
    input.addEventListener("input", function () { change(key, Number(input.value)); });
    var less = button("−", by(-1)), more = button("+", by(1));
    less.setAttribute("aria-label", T[key] + ": " + T.less); more.setAttribute("aria-label", T[key] + ": " + T.more);
    refs.sliders[key] = { input: input, out: out };
    return node("div", { className: "hr-field" }, [node("label", { htmlFor: id }, [T[key]]), node("div", { className: "hr-slide" }, [less, input, out, more])]);
  }
  function group(title, children) { return node("fieldset", {}, [node("legend", {}, [title])].concat(children)); }
  function choice(label, options, act, store) {
    return node("div", { className: "hr-choice", role: "group", "aria-label": label }, Object.keys(options).map(function (k) {
      return store[k] = button(options[k], function () { act(k); });
    }));
  }
  function turn(stage) {
    var from = null;
    stage.addEventListener("pointerdown", function (e) { if (s.view === "room") { from = { x: e.clientX, yaw: s.yaw }; stage.setPointerCapture(e.pointerId); } });
    stage.addEventListener("pointermove", function (e) { if (from) change("yaw", clamp(from.yaw - (e.clientX - from.x) * 0.3, -75, 75)); });
    ["pointerup", "pointercancel"].forEach(function (n) { stage.addEventListener(n, function () { from = null; }); });
  }
  function build(place) {
    var mode = place.getAttribute("data-room-planner");
    root = place; s = load(mode);
    refs = { sliders: {}, views: {}, units: {} };
    refs.stage = node("div", { className: "hr-stage" }); turn(refs.stage);
    refs.warn = node("p", { className: "hr-warning", role: "status" });
    refs.print = node("p", { className: "hr-print" });
    refs.picture = node("div", { className: "hr-cards" }); refs.sound = node("div", { className: "hr-sound" });
    refs.turn = node("div", { className: "hr-choice" }, [button("← " + T.left, function () { change("yaw", clamp(s.yaw + 15, -75, 75)); }), button("→ " + T.right, function () { change("yaw", clamp(s.yaw - 15, -75, 75)); }), node("small", {}, [T.drag])]);
    refs.mirrorBox = node("input", { type: "checkbox" });
    refs.mirrorBox.addEventListener("change", function () { change("mirror", refs.mirrorBox.checked); });
    refs.mirror = node("label", { className: "hr-check" }, [refs.mirrorBox, " " + T.mirror]);
    var tv = group(T.tv, [pick("size", G.SIZES.map(function (n) { return [n, n + "″ (" + Math.round(n * 2.54) + " cm)"]; })), pick("res", [["hd", "HD (1080p)"], ["4k", "4K"], ["8k", "8K"]]), slide("dist"), slide("bottom"), slide("eye"),
      node("div", { className: "hr-actions" }, [
        button(T.bestDist, function () { change("dist", clamp(Math.round(G.distanceFor(s.size, 35) * 10) / 10, RANGES.dist[0], Math.max(RANGES.dist[0], Math.floor((s.d - 0.3) * 10 + 0.001) / 10))); }),
        button(T.bestTv, function () { s.size = G.bestSize(s.dist, 35); change("bottom", Math.round(G.centered(s) * 20) / 20); }),
        button(T.bestH, function () { change("bottom", Math.round(G.centered(s) * 20) / 20); })])]);
    var layouts = pick("layout", LAYOUTS.map(function (n) { return [n, T.names2[n] || n]; }));
    refs.topField = pick("top", [["ceiling", T.ceil], ["up", T.up]]);
    var room = group(T.room, [layouts, refs.topField, slide("w"), slide("d"), slide("h"), node("div", { className: "hr-actions" }, [choice(T.unit, { m: T.m, ft: T.ft }, function (k) { change("unit", k); }, refs.units),
      button(T.reset, function () { s = defaults(mode); change("view", "top"); })])]);
    var results = [node("h3", { className: "hr-title" }, [T.picture]), refs.picture], sound = [node("h3", { className: "hr-title" }, [T.sound]), refs.sound];
    place.textContent = "";
    place.className = "hr";
    var work = node("div", {}, [refs.stage, refs.warn, refs.print, refs.mirror, refs.turn, node("div", { className: "hr-controls" }, mode === "sound" ? [room, tv] : [tv, room])]);
    [choice(T.view, T.views, function (k) { change("view", k); }, refs.views), work]
      .concat(mode === "sound" ? sound.concat(results) : results.concat(sound)).forEach(function (n) { place.appendChild(n); });
    draw();
  }
  function start() {
    var place = document.querySelector("[data-room-planner]");
    if (place && !place.classList.contains("hr")) build(place);
  }
  if (window.document$) window.document$.subscribe(start);
  else document.addEventListener("DOMContentLoaded", start);
})();
