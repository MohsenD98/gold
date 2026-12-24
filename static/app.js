"use strict";
const $ = id => document.getElementById(id);
const fa = (n, d = 0) => Number(n).toLocaleString("fa-IR", { maximumFractionDigits: d });
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };

// ---------- map
const map = L.map("map", { zoomControl: false }).setView([32.6, 53.5], 5);
L.control.zoom({ position: "topleft" }).addTo(map);
const tiles = (url, attribution, maxNativeZoom) => L.tileLayer(url, { attribution, maxZoom: 19, maxNativeZoom });
const bases = {
  "تصویر ماهواره": tiles("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", "Esri, Maxar, Earthstar Geographics", 18),
  "توپوگرافی": tiles("https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png", "© OpenStreetMap, SRTM | OpenTopoMap", 17),
  "نقشهٔ راه": tiles("https://tile.openstreetmap.org/{z}/{x}/{y}.png", "© OpenStreetMap", 19),
};
bases["تصویر ماهواره"].addTo(map);
L.control.layers(bases, null, { position: "topleft" }).addTo(map);
L.control.scale({ imperial: false, position: "bottomright" }).addTo(map);

// ---------- area
let bbox = null, box = null, busy = false;
const KM = 111.32;
function setArea(b, fit) {
  bbox = b.map(v => +v.toFixed(5));
  const [w, s, e, n] = bbox, bounds = [[s, w], [n, e]];
  if (box) box.setBounds(bounds); else box = L.rectangle(bounds, { color: "#fff", weight: 2, dashArray: "6 5", fill: false, interactive: false }).addTo(map);
  const wd = (e - w) * KM * Math.cos((s + n) / 2 * Math.PI / 180), ht = (n - s) * 110.9;
  const ok = Math.min(wd, ht) >= 4 && Math.max(wd, ht) <= 50;
  $("area").textContent = `${fa(wd, 1)} × ${fa(ht, 1)} کیلومتر` + (ok ? "" : "؛ هر ضلع باید بین ۴ تا ۵۰ کیلومتر باشد");
  $("area").classList.toggle("bad", !ok);
  $("run").disabled = !ok || busy;
  $("run").dataset.ok = ok ? "1" : "";
  if (fit) map.fitBounds(bounds, { padding: [30, 30] });
}
let drawing = false, from = null;
function setDrawing(on) {
  drawing = on; from = null;
  $("draw").setAttribute("aria-pressed", on);
  $("draw").textContent = on ? "روی نقشه بکشید" : "رسم کادر روی نقشه";
  $("map").classList.toggle("drawing", on);
  $("map").style.touchAction = on ? "none" : "";
  map.dragging[on ? "disable" : "enable"]();
}
$("draw").onclick = () => setDrawing(!drawing);
const span = (a, b) => [Math.min(a.lng, b.lng), Math.min(a.lat, b.lat), Math.max(a.lng, b.lng), Math.max(a.lat, b.lat)];
$("map").addEventListener("pointerdown", e => {
  if (!drawing || e.target.closest(".leaflet-control")) return;
  from = map.mouseEventToLatLng(e); $("map").setPointerCapture(e.pointerId); e.preventDefault();
});
$("map").addEventListener("pointermove", e => { if (from) setArea(span(from, map.mouseEventToLatLng(e))); });
$("map").addEventListener("pointerup", e => { if (from) { setArea(span(from, map.mouseEventToLatLng(e))); setDrawing(false); } });
addEventListener("keydown", e => { if (e.key === "Escape" && drawing) setDrawing(false); });
$("presets").onchange = e => { if (e.target.value) setArea(e.target.value.split(",").map(Number), true); };
const latin = s => s.replace(/[۰-۹]/g, d => "۰۱۲۳۴۵۶۷۸۹".indexOf(d)).replace(/[٫]/g, ".").replace(/[،]/g, ",");
$("goto").onsubmit = e => {
  e.preventDefault();
  const m = latin($("center").value).match(/-?\d+(\.\d+)?/g), k = Number($("side").value) / 2;
  if (!m || m.length < 2 || Math.abs(m[0]) > 80 || Math.abs(m[1]) > 180 || !k) { $("area").textContent = "مختصات را به شکل «33.68, 50.69» وارد کنید."; $("area").classList.add("bad"); return; }
  const lat = +m[0], lon = +m[1], dy = k / 110.9, dx = k / (KM * Math.cos(lat * Math.PI / 180));
  setArea([lon - dx, lat - dy, lon + dx, lat + dy], true);
};

// ---------- run
async function api(path, opt) {
  let r;
  try { r = await fetch("/api" + path, opt); } catch { throw new Error("ارتباط با برنامه قطع شد. پنجرهٔ سرور باز است؟"); }
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(typeof d.detail === "string" ? d.detail : "ورودی نامعتبر است.");
  return d;
}
function setBusy(on) { busy = on; $("run").disabled = on || !$("run").dataset.ok; $("progress").hidden = !on; }
function fail(msg) { $("error").textContent = msg || ""; $("error").hidden = !msg; }
$("run").onclick = async () => {
  fail(""); setBusy(true); show(0, "شروع");
  try {
    const { id } = await api("/runs", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({
      bbox, quality: document.querySelector("[name=q]:checked").value, min_length_m: +$("minlen").value,
      use_exposure: $("exposure").checked, preferred_strike: $("strike").value === "" ? null : +$("strike").value,
      use_alteration: $("alteration").checked, alteration_weight: $("weight").value / 100 }) });
    for (;;) {
      const s = await api("/runs/" + id);
      if (s.state === "error") throw new Error(s.msg);
      if (s.state === "done") break;
      show(s.pct, s.msg);
      await new Promise(r => setTimeout(r, 700));
    }
    await open(id);
  } catch (e) { fail(e.message); }
  setBusy(false); loadHistory();
};
function show(pct, msg) { $("progress").querySelector("b").style.width = pct + "%"; $("progress").querySelector("p").textContent = `${fa(pct)}٪ ${msg}`; }

// ---------- results
let run = null, layers = {}, pins = {}, siteLayer = null;
function clear() {
  Object.values(layers).forEach(l => l.remove()); siteLayer?.remove();
  layers = {}; pins = {}; siteLayer = null; $("checkout").replaceChildren();
}
const dir = a => ["شمالی–جنوبی", "شمال‌شرق–جنوب‌غرب", "شرقی–غربی", "شمال‌غرب–جنوب‌شرق"][Math.round(a / 45) % 4];
function reasons(t) {
  const r = [];
  if (t.crossings_1km) r.push(`${fa(t.crossings_1km)} تقاطع تا ۱ کیلومتری`);
  if (t.major_dist_m != null && t.major_dist_m < 1000) r.push(`${fa(t.major_dist_m)} متر تا خطوارهٔ بزرگ`);
  if (t.strike != null) r.push(`امتداد ${dir(t.strike)}`);
  if (t.alteration >= 60) r.push("دگرسانی قوی");
  return r.slice(0, 3).join("، ") || `تراکم ${fa(t.density, 2)} km/km²`;
}
function popup(t) {
  const row = (k, v) => [el("dt", { textContent: k }), el("dd", { textContent: v })];
  const d = el("dl", {}, ...row("امتیاز در این کادر", `${fa(t.score)} از ۱۰۰`), ...row("تراکم خطواره", `${fa(t.density, 2)} km/km²`),
    ...row("تقاطع تا ۱ کیلومتر", fa(t.crossings_1km)), ...row("خطوارهٔ بزرگ", t.major_dist_m == null ? "ندارد" : `${fa(t.major_dist_m)} متر`),
    ...row("امتداد غالب", t.strike == null ? "پراکنده" : `${fa(t.strike)}° (${dir(t.strike)})`),
    ...row("تأیید دیدهای راداری", `${fa(t.support * 100)}٪`), ...(t.alteration != null ? row("دگرسانی", `${fa(t.alteration)} از ۱۰۰`) : []),
    ...row("ارتفاع / شیب", `${fa(t.elevation)} متر / ${fa(t.slope)}°`), ...row("مساحت", `${fa(t.area_km2, 2)} km²`));
  return el("div", {}, el("strong", { textContent: `نقطهٔ ${fa(t.id)}` }), d,
    el("a", { href: `https://www.google.com/maps/search/?api=1&query=${t.lat},${t.lon}`, target: "_blank", rel: "noopener", textContent: "باز کردن در گوگل‌مپ" }));
}
async function open(id) {
  const r = await api(`/runs/${id}/result`), lin = await (await fetch(`/api/runs/${id}/files/lineaments.geojson`)).json();
  clear(); run = id; $("results").hidden = false; $("legend").hidden = false;
  setArea(r.grid.bbox, true);
  $("warnings").replaceChildren(...r.warnings.map(w => el("p", { className: "note", textContent: w })));
  const st = (v, k) => el("div", {}, el("b", { textContent: v }), k);
  $("stats").replaceChildren(st(fa(r.stats.lineaments), "خطواره"), st(fa(r.stats.crossings), "تقاطع"), st(fa(r.stats.exposed_share * 100) + "٪", "سنگ رخنمون‌دار"));
  // layers
  const url = n => `/api/runs/${id}/files/${n}.png`;
  for (const o of r.overlays) layers[o.name] = L.imageOverlay(url(o.name), o.bounds, { opacity: .8, className: o.name });
  layers.lines = L.geoJSON(lin, { style: f => ({ color: f.properties.support > .99 ? "#4dd0e1" : "#b2ebf2", weight: f.properties.km >= 3 ? 3 : 1.6, opacity: .95 }),
    onEachFeature: (f, l) => l.bindTooltip(`${fa(f.properties.km, 1)} کیلومتر، امتداد ${fa(f.properties.strike)}°`, { sticky: true }) });
  layers.targets = L.layerGroup(r.targets.flatMap(t => {
    const poly = L.polygon(t.polygon.map(p => [p[1], p[0]]), { color: "#ffc83d", weight: 2, fill: false, interactive: false });
    pins[t.id] = L.marker([t.lat, t.lon], { icon: L.divIcon({ className: "pin", html: `<span class="num">${fa(t.id)}</span>`, iconSize: [28, 28] }), title: `نقطهٔ ${t.id}` })
      .bindPopup(() => popup(t), { minWidth: 230 }).on("popupopen", () => mark(t.id));
    return [poly, pins[t.id]];
  }));
  const on = new Set(["score", "lines", "targets"]);
  const names = [["targets", "نقاط ساختاری"], ["lines", "خطواره‌ها"], ...r.overlays.map(o => [o.name, o.title])];
  $("layers").replaceChildren(...names.map(([n, title]) => {
    const c = el("input", { type: "checkbox", checked: on.has(n) });
    const put = () => { c.checked ? layers[n].addTo(map) : layers[n].remove(); if (n.startsWith("sar") && c.checked) layers[n].bringToBack?.(); };
    c.onchange = put; if (c.checked) put();
    return el("label", {}, c, title);
  }));
  $("opacity").oninput();
  // targets
  $("targets").replaceChildren(...(r.targets.length ? r.targets.map(t => {
    const b = el("button", { type: "button" }, el("span", { className: "num", textContent: fa(t.id) }),
      el("span", { className: "why" }, el("b", { textContent: `${t.lat.toFixed(4)}, ${t.lon.toFixed(4)}` }), reasons(t)), el("span", { className: "sc", textContent: fa(t.score) }));
    b.onclick = () => { layers.targets.addTo(map); map.flyTo([t.lat, t.lon], Math.max(map.getZoom(), 14), { duration: .8 }); pins[t.id].openPopup(); };
    const li = el("li", {}, b); li.dataset.id = t.id; return li;
  }) : [el("li", { textContent: "نقطهٔ برجسته‌ای پیدا نشد." })]));
  rose(r.rose);
  const files = { "targets.kml": "KML (گوگل‌ارث)", "targets.csv": "CSV (اکسل)", "targets.geojson": "GeoJSON نقاط", "lineaments.geojson": "GeoJSON خطواره‌ها", "score.tif": "GeoTIFF امتیاز" };
  $("downloads").replaceChildren(...Object.entries(files).map(([f, t]) => el("a", { href: `/api/runs/${id}/files/${f}`, download: f, textContent: t })));
  const look = { ascending: "صعودی", descending: "نزولی" };
  $("sources").textContent = "داده: " + r.sources.map(s => s.source + (look[s.look] ? ` ${look[s.look]}` : "") + (s.dates.length ? ` (${fa(s.dates.length)} ${s.band === "L" ? "سال" : "تاریخ"})` : "")).join("؛ ");
}
function mark(id) { document.querySelectorAll("#targets li").forEach(l => l.classList.toggle("on", l.dataset.id == id)); }
$("opacity").oninput = () => Object.values(layers).forEach(l => l instanceof L.ImageOverlay && l.setOpacity($("opacity").value / 100));

function rose(v) {
  const max = Math.max(...v, .001), R = 74, sum = v.reduce((a, b) => a + b, 0), top = v.indexOf(Math.max(...v));
  const pt = (a, r) => `${(100 + r * Math.sin(a * Math.PI / 180)).toFixed(1)} ${(100 - r * Math.cos(a * Math.PI / 180)).toFixed(1)}`;
  let s = `<circle cx="100" cy="100" r="${R}"/><circle cx="100" cy="100" r="${R / 2}"/><line x1="100" y1="22" x2="100" y2="178"/><line x1="22" y1="100" x2="178" y2="100"/>`;
  v.forEach((x, i) => { const r = R * Math.sqrt(x / max); if (r > .5) for (const o of [0, 180]) { const a = i * 10 + o + .8, b = a + 8.4;
    s += `<path d="M100 100L${pt(a, r)}A${r} ${r} 0 0 1 ${pt(b, r)}Z"><title>${fa(i * 10)} تا ${fa(i * 10 + 10)} درجه: ${fa(x, 1)} کیلومتر</title></path>`; } });
  s += `<text x="100" y="16">شمال</text><text x="100" y="194">جنوب</text><text x="192" y="104">شرق</text><text x="8" y="104">غرب</text>`;
  $("rose").innerHTML = `<svg viewBox="-6 0 212 200" role="img" aria-label="نمودار گل‌سرخی امتداد خطواره‌ها">${s}</svg>`;
  $("rose").append(el("figcaption", { textContent: sum ? `بیشترین طول در امتداد ${fa(top * 10)} تا ${fa(top * 10 + 10)} درجه است (${dir(top * 10 + 5)}، ${fa(100 * v[top] / sum)}٪ کل طول).` : "خطواره‌ای پیدا نشد." }));
}

$("check").onclick = async () => {
  const b = $("check"), out = $("checkout"); b.disabled = true; out.replaceChildren(el("p", { className: "hint", textContent: "در حال دریافت از USGS…" }));
  try {
    const r = await api(`/runs/${run}/check`);
    siteLayer?.remove();
    if (!r.n) { out.replaceChildren(el("p", { className: "hint", textContent: "در این کادر معدن یا رخداد طلایی در پایگاه USGS ثبت نشده است. این پایگاه برای ایران بسیار ناقص است." })); return; }
    siteLayer = L.layerGroup(r.sites.map(s => L.marker([s.lat, s.lon], { icon: L.divIcon({ className: "", html: '<div class="site"></div>', iconSize: [13, 13] }) })
      .bindPopup(el("div", {}, el("strong", { textContent: s.name || "بی‌نام" }), el("br"), `${s.status}؛ رتبهٔ امتیاز: ${fa(s.rank)}٪`)))).addTo(map);
    const pct = r.score.auc * 100, base = r.expo.auc * 100;
    out.replaceChildren(
      el("p", { textContent: `${fa(r.n)} نقطهٔ طلا ثبت شده است. میانگین رتبهٔ آن‌ها:` }),
      el("table", {}, ...[["امتیاز این برنامه", pct], ["فقط پستی‌وبلندی (خط مبنا)", base], ["انتخاب تصادفی", 50]].map(([k, v]) =>
        el("tr", {}, el("td", { textContent: k }), el("td", { textContent: fa(v) + "٪" })))),
      el("p", { textContent: pct > base + 5 && pct > 55 ? "در این کادر، امتیاز بهتر از خط مبنا عمل کرده است." : "در این کادر، امتیاز چیزی بیشتر از «معدن‌ها در کوه‌اند» نمی‌گوید." }),
      el("p", { className: "hint", textContent: (r.n < 8 ? "تعداد نقاط برای نتیجه‌گیری کم است. " : "") + "معدن روباز خودش سطح زمین را به هم زده و ممکن است رادار همان را دیده باشد، نه زمین‌شناسی را." }),
      el("table", {}, el("tr", {}, el("th", { textContent: "نام" }), el("th", { textContent: "رتبه" })), ...r.sites.slice().sort((a, b) => b.rank - a.rank).slice(0, 12).map(s => el("tr", {}, el("td", { textContent: s.name || "بی‌نام" }), el("td", { textContent: fa(s.rank) + "٪" })))));
  } catch (e) { out.replaceChildren(el("p", { className: "note bad", textContent: e.message })); }
  finally { b.disabled = false; }
};

async function loadHistory() {
  try {
    const h = await api("/runs"); $("historybox").hidden = !h.length;
    $("history").replaceChildren(...h.slice(0, 8).map(r => {
      const b = el("button", { type: "button", textContent: `${new Date(r.created).toLocaleString("fa-IR", { dateStyle: "medium", timeStyle: "short" })}، مرکز ${fa((r.bbox[1] + r.bbox[3]) / 2, 2)}، ${fa((r.bbox[0] + r.bbox[2]) / 2, 2)}` });
      b.onclick = () => { fail(""); open(r.id).then(() => $("results").scrollIntoView()).catch(e => fail(e.message)); };
      return el("li", {}, b);
    }));
  } catch { /* history is optional */ }
}
loadHistory();
