"use strict";
const $ = s => document.querySelector(s), RENK = {ezgi:"#ff7a4d",karsi:"#f2b24b",akor:"#7fc4ae",ostinato:"#e9e2cf",bas:"#6fa9c9",zemin:"#4f8577",doku:"#bcaae6",nabiz:"#cdd86a",vurus:"#ff5340"};
const IGNE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6l-1 7 4 4H6l4-4zM12 14v7"/></svg>', CAL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>', DUR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>', KALP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20S4 15 4 9a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 6-8 11-8 11z"/></svg>';
const DIL = localStorage.getItem("kavis.dil") || (/^tr/i.test(navigator.language) ? "tr" : "en"); document.documentElement.lang = DIL;
let T, D, sekme = "genel", etiket = "", listeSuz = "hepsi", adet = 1, parcalar = [], isler = [], secili = null, notalar = null, acikCalgi = null, silOnay = null;
const el = (ad, oz = {}, ...c) => { const e = document.createElement(ad); for (const [k, v] of Object.entries(oz)) { if (k === "html") e.innerHTML = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else if (v === true) e.setAttribute(k, ""); else if (v !== false && v != null) e.setAttribute(k, v); } e.append(...c.filter(x => x != null)); return e; };
const t = (m, ...d) => d.reduce((s, x, i) => s.replaceAll(`{${i}}`, x), T?.sozluk[m] ?? m);          // Türkçe metin -> seçili dil (sözlük: dil.py)
const kucuk = s => s.toLocaleLowerCase(DIL), sureYaz = s => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0"), kopya = x => JSON.parse(JSON.stringify(x));
async function api(y, g) { const r = await fetch("/api/" + y, g ? {method:"POST", headers:{"Content-Type":"application/json", "X-Dil":DIL}, body:JSON.stringify(g)} : {headers:{"X-Dil":DIL}}); const j = await r.json(); if (j.hata) throw new Error(j.hata); return j; }
let bz; function bildir(m, sn = 5) { const b = $("#bildirim"); b.textContent = m; b.classList.add("acik"); clearTimeout(bz); bz = setTimeout(() => b.classList.remove("acik"), sn * 1000); }
const dene = f => async (...a) => { try { await f(...a); } catch (e) { bildir(e.message === "Failed to fetch" ? t("Program kapanmış görünüyor. Kısayoldan yeniden aç.") : e.message, 8); } };

// ---------- durum
function yeniDurum(h) { return {hava:h, sure:60, ayar:kopya(T.havalar[h].tam), cizgi:kopya(T.havalar[h].cizgi), olaylar:[], gorevler:Object.fromEntries(Object.keys(T.gorevler).map(g => [g, {durum:"oto", db:0, calgi:[]}])), yasak:[], sabit:[]}; }
function sakla() { localStorage.setItem("kavis.durum", JSON.stringify(D)); }
function havaSec(h) { const y = kopya(T.havalar[h].tam); for (const k of D.sabit) y[k] = D.ayar[k]; D.hava = h; D.ayar = y; D.cizgi = kopya(T.havalar[h].cizgi); ciz(); hepsi(); }
const etk = (id, a) => el("label", {for:id, "data-d":t("değişti")}, a.ad);
const degisti = a => D.ayar[a.id] !== T.havalar[D.hava].tam[a.id];
function hepsi() { sakla(); havalarCiz(); sekmelerCiz(); panelCiz(); ciz(); sureGoster(); if (listeSuz === "hava") listeCiz(); }

// ---------- havalar
function havalarCiz() {
  const et = [...new Set(Object.values(T.havalar).flatMap(h => h.etiket))];
  $("#etiketler").replaceChildren(...["", ...et].map(e => el("button", {type:"button", "aria-pressed":String(e === etiket), onclick:() => { etiket = e; havalarCiz(); }}, e ? e[0].toLocaleUpperCase(DIL) + e.slice(1) : t("Hepsi"))));
  const l = Object.entries(T.havalar).filter(([, h]) => !etiket || h.etiket.includes(etiket)), odak = document.activeElement?.dataset?.h;
  $("#havalar").replaceChildren(...l.map(([k, h], i) => el("button", {type:"button", class:"hava", role:"radio", "data-h":k, "aria-checked":String(k === D.hava), tabindex:k === D.hava || (i === 0 && !l.some(x => x[0] === D.hava)) ? "0" : "-1", onclick:() => havaSec(k),
    onkeydown:e => { const y = {ArrowDown:1, ArrowRight:1, ArrowUp:-1, ArrowLeft:-1}[e.key]; if (!y) return; e.preventDefault(); const q = l[(i + y + l.length) % l.length][0]; havaSec(q); $(`[data-h=${q}]`).focus(); },
    html:`<strong>${h.ad}</strong><span>${h.ozet}</span><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M${h.cizgi.map(p => p[0] * 96 + 2 + " " + (96 - p[1] * 92)).join("L")}"/></svg>`})));
  if (odak) $(`[data-h="${odak}"]`)?.focus();
}

// ---------- ayar paneli
function sekmelerCiz() {
  $("#sekmeler").replaceChildren(...T.gruplar.map(([k, ad], i) => { const n = T.ayarlar.filter(a => a.grup === k && degisti(a)).length + (k === "calgi" ? D.yasak.length + Object.values(D.gorevler).filter(g => g.durum !== "oto" || g.db || g.calgi.length).length : 0);
    return el("button", {type:"button", role:"tab", id:"s-" + k, "aria-selected":String(k === sekme && !$("#ara").value), tabindex:k === sekme ? "0" : "-1", onclick:() => { sekme = k; $("#ara").value = ""; sekmelerCiz(); panelCiz(); },
      onkeydown:e => { const y = {ArrowRight:1, ArrowLeft:-1}[e.key]; if (!y) return; sekme = T.gruplar[(i + y + T.gruplar.length) % T.gruplar.length][0]; $("#ara").value = ""; sekmelerCiz(); panelCiz(); $("#s-" + sekme).focus(); }}, ad, n ? el("sup", {title:t("{0} değişiklik", n)}, String(n)) : null); }));
}
function ayarKutusu(a) {
  const k = el("div", {class:"ayar" + (degisti(a) ? " degisti" : "")}), id = "a-" + a.id, v = D.ayar[a.id];
  const koy = (x, son) => { D.ayar[a.id] = x; k.classList.toggle("degisti", degisti(a)); sakla(); if (son) sekmelerCiz(); };
  const igne = el("button", {type:"button", class:"igne", "aria-pressed":String(D.sabit.includes(a.id)), title:t("Sabitle: hava değişse de bu ayar aynı kalır"), "aria-label":t("{0} ayarını sabitle", a.ad), html:IGNE, onclick:() => { D.sabit = D.sabit.includes(a.id) ? D.sabit.filter(x => x !== a.id) : [...D.sabit, a.id]; igne.setAttribute("aria-pressed", String(D.sabit.includes(a.id))); sakla(); }});
  if (a.tur === "kaydirac") {
    const r = el("input", {type:"range", id, min:a.alt, max:a.ust, step:a.adim, value:v}), n = el("input", {type:"number", min:a.alt, max:a.ust, step:a.adim, value:v, "aria-label":t("{0} değeri", a.ad)}), boya = () => r.style.setProperty("--d", (r.value - a.alt) / (a.ust - a.alt) * 100 + "%"); boya();
    r.oninput = () => { n.value = r.value; boya(); koy(+r.value); }; r.onchange = () => koy(+r.value, 1); n.onchange = () => { const x = Math.min(a.ust, Math.max(a.alt, +n.value || 0)); n.value = r.value = x; boya(); koy(x, 1); };
    k.append(el("div", {class:"ayarUst"}, etk(id, a), n, el("span", {class:"birim"}, a.birim), igne), r); if (a.uclar[0]) k.append(el("div", {class:"uclar"}, el("span", {}, a.uclar[0]), el("span", {}, a.uclar[1])));
  } else if (a.tur === "secim") { const s = el("select", {id, onchange:() => koy(s.value, 1)}, ...a.secenekler.map(([d, ad]) => el("option", {value:d, selected:d === v}, ad))); k.append(el("div", {class:"ayarUst"}, etk(id, a), igne), s); }
  else { const c = el("input", {type:"checkbox", id, checked:v, onchange:() => koy(c.checked, 1)}); k.append(el("div", {class:"ayarUst"}, c, etk(id, a), igne)); }
  if (a.aciklama) k.append(el("small", {}, a.aciklama)); return k;
}
function panelCiz() {
  const p = $("#panel"), q = kucuk($("#ara").value.trim()), yal = $("#yalniz").checked, uy = s => !q || q.split(/\s+/).every(w => kucuk(s).includes(w)); p.replaceChildren();
  const l = T.ayarlar.filter(a => (q ? uy([a.ad, a.aciklama, a.ara, ...a.uclar || [], ...(a.secenekler || []).map(s => s[1])].join(" ")) : yal || a.grup === sekme) && (!yal || degisti(a)));
  if (l.length) p.append(el("div", {class:"izgara"}, ...l.map(ayarKutusu)));
  const cl = Object.entries(T.calgilar).filter(([k, c]) => (!yal || D.yasak.includes(k)) && (!q || uy(c.ad + " " + c.aile))), gl = Object.entries(T.gorevler).filter(([k, g]) => (!q || uy(g.ad + " " + g.aciklama)) && (!yal || D.gorevler[k].durum !== "oto" || D.gorevler[k].db || D.gorevler[k].calgi.length));
  if (q || yal || sekme === "calgi") { if (gl.length) p.append(...gl.map(gorevSatiri)); if (cl.length) p.append(...calgiListesi(cl)); }
  if (!p.children.length) p.append(el("p", {class:"bos"}, q ? t("“{0}” diye bir ayar ya da çalgı yok. Başka bir kelime dene.", $("#ara").value) : t("Henüz bir şey değiştirmedin, her şey havanın kendi ayarında.")));
}
function gorevSatiri([k, g]) {
  const G = D.gorevler[k], cik = () => { sakla(); sekmelerCiz(); const y = gorevSatiri([k, g]); s.replaceWith(y); }, db = el("output", {}, (G.db > 0 ? "+" : "") + G.db + " dB"), r = el("input", {type:"range", min:-18, max:12, step:1, value:G.db, "aria-label":t("{0} ses düzeyi", g.ad)}); const boya = () => r.style.setProperty("--d", (G.db + 18) / 30 * 100 + "%"); boya(); r.oninput = () => { G.db = +r.value; db.textContent = (G.db > 0 ? "+" : "") + G.db + " dB"; boya(); sakla(); }; r.onchange = sekmelerCiz;
  const uygun = Object.entries(T.calgilar).filter(([c, x]) => g.turler.includes(x.tur) && !D.yasak.includes(c) && !G.calgi.includes(c)), ek = el("select", {"aria-label":t("{0} için çalgı seç", g.ad), onchange:() => { G.calgi.push(ek.value); cik(); }}, el("option", {value:""}, t(G.calgi.length ? "Çalgı ekle" : "Çalgıyı kendisi seçsin")), ...T.aileler.map(a => { const o = uygun.filter(x => x[1].aile === a); return o.length ? el("optgroup", {label:a}, ...o.map(([c, x]) => el("option", {value:c}, x.ad))) : null; }));
  const s = el("div", {class:"gorev" + (G.durum === "kapali" ? " kapali" : "")}, el("div", {}, el("strong", {}, el("i", {style:"background:" + RENK[k]}), g.ad), el("small", {}, g.aciklama)),
    el("div", {class:"uclu", role:"radiogroup", "aria-label":g.ad}, ...[["oto", "Kendisi"], ["hep", "Hep çalsın"], ["kapali", "Kapalı"]].map(([d, ad]) => el("button", {type:"button", role:"radio", "aria-checked":String(G.durum === d), onclick:() => { G.durum = d; cik(); }}, t(ad)))),
    el("div", {class:"dbs"}, r, db), el("div", {class:"secili"}, ...G.calgi.map(c => el("button", {type:"button", class:"x", title:t("Çıkar"), "aria-label":t("{0} çalgısını çıkar", T.calgilar[c].ad), onclick:() => { G.calgi = G.calgi.filter(x => x !== c); cik(); }}, T.calgilar[c].ad + " ×")), ek)); return s;
}
function calgiListesi(l) {
  const koy = (cs, kapat) => { D.yasak = kapat ? [...new Set([...D.yasak, ...cs])] : D.yasak.filter(x => !cs.includes(x)); if (kapat) for (const g of Object.values(D.gorevler)) g.calgi = g.calgi.filter(c => !cs.includes(c)); sakla(); sekmelerCiz(); const y = $("#panel").closest("section").scrollTop; panelCiz(); $("#panel").closest("section").scrollTop = y; };
  return [el("div", {class:"cBas"}, el("h2", {}, t("Çalgı süzgeci")), el("p", {}, t("Üstü çizilen çalgı hiç kullanılmaz.")), D.yasak.length ? el("button", {type:"button", onclick:() => koy(Object.keys(T.calgilar), false)}, t("Hepsini geri aç")) : null),
    ...T.aileler.map(a => { const o = l.filter(x => x[1].aile === a); if (!o.length) return null; const hep = o.every(x => D.yasak.includes(x[0])); return el("div", {class:"aile"}, el("h3", {}, a, el("button", {type:"button", onclick:() => koy(o.map(x => x[0]), !hep)}, t(hep ? "hepsini aç" : "hepsini kapat"))), el("div", {}, ...o.map(([c, x]) => el("button", {type:"button", class:"cal", "aria-pressed":String(!D.yasak.includes(c)), onclick:() => koy([c], !D.yasak.includes(c))}, x.ad)))); }).filter(Boolean)];
}

// ---------- çizgi
const tv = $("#tuval"), cx = tv.getContext("2d"), KEN = {l:12, r:12, u:16, a:24}; let sur = null, sNokta = 0;
const OLAY = {vurus:"Vuruş", sus:"Sus", kabarma:"Kabarma"}, X = x => KEN.l + x * (tv.clientWidth - KEN.l - KEN.r), Yy = y => KEN.u + (1 - y) * (tv.clientHeight - KEN.u - KEN.a);
function ciz() {
  if (!D) return; const w = tv.clientWidth, h = tv.clientHeight, o = devicePixelRatio || 1; if (tv.width !== Math.round(w * o) || tv.height !== Math.round(h * o)) { tv.width = Math.round(w * o); tv.height = Math.round(h * o); } cx.setTransform(o, 0, 0, o, 0, 0); cx.clearRect(0, 0, w, h);
  const s = D.sure, taban = h - KEN.a, ad = [1, 2, 5, 10, 15, 30, 60, 120].find(a => a / s * w > 56) || 120; cx.font = "12px Bahnschrift, sans-serif"; cx.textBaseline = "alphabetic"; cx.lineWidth = 1;
  for (let z = 0; z <= s; z += ad) { const x = X(z / s); cx.strokeStyle = "#263a33"; cx.beginPath(); cx.moveTo(x, KEN.u); cx.lineTo(x, taban); cx.stroke(); cx.fillStyle = "#a9b8b0"; cx.textAlign = z === 0 ? "left" : x > w - 30 ? "right" : "center"; cx.fillText(sureYaz(z), x, h - 7); }
  const P = notalar && notalar.sure === s ? notalar : null;
  if (P) { for (const b of P.ozet.bolumler) { const x = X(b.t / s); cx.strokeStyle = "#4a6158"; cx.beginPath(); cx.moveTo(x, KEN.u); cx.lineTo(x, taban); cx.stroke(); }
    const per = P.notalar.filter(n => n[0] !== "nabiz" && !(n[0] === "vurus" && n[3] === 60)).map(n => n[3]), lo = Math.min(...per, 40) - 1, hi = Math.max(...per, 70) + 1, yuk = Math.max(2, (taban - KEN.u - 26) / (hi - lo));
    for (const [g, z, sn, p, v] of P.notalar) { cx.fillStyle = RENK[g]; const x = X(z / s), en = Math.max(1.5, X((z + sn) / s) - x - .5); cx.globalAlpha = .25 + .6 * v; if (g === "nabiz") cx.fillRect(x, taban - 4 - 8 * v, 1.6, 4 + 8 * v); else if (g === "vurus") { cx.globalAlpha = .8; cx.fillRect(x - 1, taban - 22, 2.5, 22); } else cx.fillRect(x, KEN.u + (hi - p) * yuk, en, Math.max(1.5, Math.min(5, yuk - .5))); } cx.globalAlpha = 1; }
  for (const o of D.olaylar) { const x = X(o.t / s); if (o.tur === "sus") { cx.fillStyle = "rgba(237,240,235,.16)"; cx.fillRect(x, KEN.u, X(Math.min(s, o.t + o.sn) / s) - x, taban - KEN.u); } cx.strokeStyle = cx.fillStyle = "#edf0eb"; cx.lineWidth = 1.5; cx.setLineDash(o.tur === "kabarma" ? [3, 3] : []); cx.beginPath(); cx.moveTo(x, KEN.u); cx.lineTo(x, taban); cx.stroke(); cx.setLineDash([]); cx.textAlign = x > w - 70 ? "right" : "left"; cx.fillText(t(OLAY[o.tur]), x + (x > w - 70 ? -5 : 5), KEN.u + 10); }
  const c = D.cizgi, yol = () => { cx.beginPath(); cx.moveTo(X(0), Yy(c[0][1])); for (const p of c) cx.lineTo(X(p[0]), Yy(p[1])); cx.lineTo(X(1), Yy(c.at(-1)[1])); }; cx.lineJoin = "round"; yol(); cx.strokeStyle = "rgba(20,33,29,.75)"; cx.lineWidth = 7; cx.stroke(); yol(); cx.strokeStyle = "#ff6a3d"; cx.lineWidth = 3; cx.stroke();
  c.forEach((p, i) => { cx.beginPath(); cx.arc(X(p[0]), Yy(p[1]), 6, 0, 7); cx.fillStyle = "#edf0eb"; cx.fill(); cx.lineWidth = 3; cx.strokeStyle = document.activeElement === tv && i === sNokta ? "#ffd23d" : "#ff6a3d"; cx.stroke(); });
  if (P && ses.src && calan === P.id) { const x = X(ses.currentTime / s); cx.strokeStyle = "#ffffff"; cx.lineWidth = 1.5; cx.beginPath(); cx.moveTo(x, KEN.u - 6); cx.lineTo(x, taban); cx.stroke(); }
}
const yer = e => { const b = tv.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; }, deger = (x, y) => [Math.min(1, Math.max(0, (x - KEN.l) / (tv.clientWidth - KEN.l - KEN.r))), Math.min(1, Math.max(0, 1 - (y - KEN.u) / (tv.clientHeight - KEN.u - KEN.a)))];
const bul = (x, y) => { let i = D.cizgi.findIndex(p => Math.hypot(X(p[0]) - x, Yy(p[1]) - y) < 14); if (i >= 0) return {nokta:i}; i = D.olaylar.findIndex(o => Math.abs(X(o.t / D.sure) - x) < 6); return i >= 0 ? {olay:i} : null; };
tv.onpointerdown = e => { if (e.button) return; const [x, y] = yer(e); tv.setPointerCapture(e.pointerId); sur = bul(x, y); if (!sur && D.cizgi.length < 24) { const d = deger(x, y); D.cizgi.push(d); D.cizgi.sort((a, b) => a[0] - b[0]); sur = {nokta:D.cizgi.indexOf(d)}; } if (sur?.nokta >= 0) sNokta = sur.nokta; ciz(); };
tv.onpointermove = e => { const [x, y] = yer(e); if (!sur) { tv.style.cursor = bul(x, y) ? "grab" : "crosshair"; return; } const d = deger(x, y); if (sur.nokta >= 0) { const i = sur.nokta, c = D.cizgi; d[0] = Math.min(c[i + 1] ? c[i + 1][0] - .004 : 1, Math.max(c[i - 1] ? c[i - 1][0] + .004 : 0, d[0])); c[i] = d; } else D.olaylar[sur.olay].t = +(d[0] * D.sure).toFixed(2); ciz(); };
tv.onpointerup = tv.onpointercancel = () => { if (sur) { sur = null; sakla(); } };
const cikar = b => { if (b?.nokta >= 0 && D.cizgi.length > 2) D.cizgi.splice(b.nokta, 1); else if (b?.olay >= 0) D.olaylar.splice(b.olay, 1); sNokta = Math.min(sNokta, D.cizgi.length - 1); sakla(); ciz(); };
tv.oncontextmenu = e => { e.preventDefault(); cikar(bul(...yer(e))); }; tv.ondblclick = e => cikar(bul(...yer(e))); tv.onfocus = tv.onblur = ciz;
tv.onkeydown = e => { const c = D.cizgi; if (e.key === "ArrowRight") sNokta = Math.min(c.length - 1, sNokta + 1); else if (e.key === "ArrowLeft") sNokta = Math.max(0, sNokta - 1); else if (e.key === "ArrowUp") c[sNokta][1] = Math.min(1, c[sNokta][1] + .05); else if (e.key === "ArrowDown") c[sNokta][1] = Math.max(0, c[sNokta][1] - .05); else if (e.key === "Delete") cikar({nokta:sNokta}); else return; e.preventDefault(); $("#ipucu").textContent = t("{0}, güç yüzde {1}", sureYaz(c[sNokta][0] * D.sure), Math.round(c[sNokta][1] * 100)); sakla(); ciz(); };
new ResizeObserver(ciz).observe(tv);
const BICIM = {"Düz":[[0, .5], [1, .5]], "Yükselen":[[0, .15], [.6, .5], [1, 1]], "Tepe":[[0, .2], [.7, .95], [1, .25]], "Dalga":[[0, .25], [.2, .65], [.4, .3], [.62, .8], [.8, .4], [1, .7]], "Birden":[[0, .2], [.58, .3], [.6, .95], [1, .85]], "Azalan":[[0, .85], [.5, .5], [1, .15]]};
function sureGoster() { $("#dk").value = Math.floor(D.sure / 60); $("#sn").value = Math.round(D.sure % 60); }
function sureOku() { const y = Math.min(600, Math.max(10, (+$("#dk").value || 0) * 60 + (+$("#sn").value || 0))); D.olaylar.forEach(o => o.t = Math.min(o.t, y - .5)); D.sure = y; sureGoster(); sakla(); ciz(); }

// ---------- çalar
const ses = $("#audio"), yerr = $("#cYer"); let calan = null;
async function ac(id, cal = true) { const p = await api("parca/" + id); notalar = p; secili = id; $("#koru").disabled = false; if (calan !== id) { ses.src = "/api/ses/" + id; calan = id; } ses.loop = $("#tekrar").getAttribute("aria-pressed") === "true" || p.ist.ayar.dongu; $("#tekrar").setAttribute("aria-pressed", String(ses.loop)); $("#oynat").disabled = yerr.disabled = false; $("#cAd").textContent = p.ad; $("#cAlt").textContent = p.ozet.ton; $("#cS").textContent = sureYaz(p.sure);
  if (p.sure !== D.sure) { D.sure = p.sure; sureGoster(); } $("#sahneAd").textContent = p.ad; $("#sahneAlt").textContent = t("{0} · dakikada {1} vuruş · {2} nota · {3}", p.ozet.ton, Math.round(p.ozet.tempo), p.ozet.nota, p.ozet.calgilar.join("; ")); if (cal) await ses.play(); listeCiz(); ciz(); }
$("#oynat").onclick = () => ses.paused ? ses.play() : ses.pause();
ses.onplay = ses.onpause = () => { $("#oynat").innerHTML = ses.paused ? CAL : DUR; $("#oynat").setAttribute("aria-label", t(ses.paused ? "Çal" : "Duraklat")); listeCiz(); kare(); };
ses.onerror = () => ses.src && bildir(t("Bu müzik açılamadı. Dosyası silinmiş olabilir."));
function kare() { const z = ses.currentTime, s = ses.duration || 1; $("#cT").textContent = sureYaz(z); if (!yerr.matches(":active")) yerr.value = z / s * 1000; yerr.style.setProperty("--d", yerr.value / 10 + "%"); ciz(); if (!ses.paused) requestAnimationFrame(kare); }
yerr.oninput = () => { ses.currentTime = yerr.value / 1000 * (ses.duration || 0); kare(); }; $("#cSes").oninput = e => { ses.volume = (e.target.value / 100) ** 1.6; e.target.style.setProperty("--d", e.target.value + "%"); };
$("#tekrar").onclick = e => { ses.loop = !ses.loop; e.target.setAttribute("aria-pressed", String(ses.loop)); };
document.addEventListener("keydown", e => { if (e.code === "Space" && !/INPUT|SELECT|BUTTON|TEXTAREA/.test(e.target.tagName) && ses.src) { e.preventDefault(); $("#oynat").click(); } });

// ---------- üretim ve liste
$("#bestele").onclick = dene(async () => { const s = parcalar.find(p => p.id === secili), koru = s ? Object.fromEntries([...document.querySelectorAll("#koru input:checked")].map(c => [c.value, true])) : {}; await api("bestele", {...D, adet, koru, tohum:s?.ist.tohum}); await isBak(); });
let ibz; async function isBak() { clearTimeout(ibz); const onc = new Set(isler.filter(i => ["sirada", "calisiyor"].includes(i.durum)).map(i => i.id)); isler = await api("isler"); const bit = isler.filter(i => onc.has(i.id) && i.durum === "bitti"); islerCiz(); if (bit.length) { parcalar = await api("liste"); listeCiz(); if (ses.paused) await dene(ac)(bit[0].id); } if (isler.some(i => ["sirada", "calisiyor"].includes(i.durum))) ibz = setTimeout(dene(isBak), 350); }
const gizliHata = new Set();
function islerCiz() { const l = isler.filter(i => ["sirada", "calisiyor"].includes(i.durum) || (i.durum === "hata" && !gizliHata.has(i.id))); $("#isler").replaceChildren(...l.map(i => el("div", {class:"is" + (i.durum === "hata" ? " hata" : "")}, i.durum === "sirada" ? el("button", {type:"button", onclick:dene(async () => { await api("iptal", {id:i.id}); await isBak(); })}, t("Vazgeç")) : i.durum === "hata" ? el("button", {type:"button", onclick:() => { gizliHata.add(i.id); islerCiz(); }}, t("Kapat")) : null, el("strong", {}, i.ad), " · " + i.m, i.durum === "calisiyor" ? el("progress", {max:1, value:i.p, "aria-label":t("{0} ilerlemesi", i.ad)}) : null))); }
function listeCiz() {
  if (document.activeElement?.matches?.("#liste input, #liste select")) return;
  const l = parcalar.filter(p => listeSuz === "hepsi" || (listeSuz === "begeni" ? p.begeni : p.hava === D.hava));
  $("#liste").replaceChildren(...(l.length ? l.map(p => { const c = calan === p.id && !ses.paused, ad = el("input", {value:p.ad, "aria-label":t("Müziğin adı"), maxlength:80, onkeydown:e => e.key === "Enter" && ad.blur(), onchange:dene(async () => { await api("duzelt", {id:p.id, ad:ad.value}); p.ad = ad.value.trim() || p.ad; if (secili === p.id) $("#cAd").textContent = $("#sahneAd").textContent = p.ad; })});
    const kay = el("select", {"aria-label":t("{0} müziğini kaydet", p.ad), onchange:dene(async () => { const b = kay.value; kay.value = ""; kay.blur(); bildir(t(b === "kanallar" ? "Kanallar ayrılıyor, biraz sürebilir…" : "Kaydediliyor…"), 60); const r = await api("kaydet", {id:p.id, bicim:b}); bildir(t("Kaydedildi: {0}", r.yol), 9); })}, ...[["", "Kaydet"], ["mp3", "MP3 (küçük dosya)"], ["wav", "WAV (en iyi kalite)"], ["kanallar", "Kanallar ayrı ayrı"], ["midi", "Notalar (MIDI)"]].map(([d, a]) => el("option", {value:d}, t(a))));
    return el("li", {class:"parca" + (secili === p.id ? " secilmis" : "")}, el("div", {class:"pUst"}, el("button", {type:"button", class:"cal2", "aria-label":t(c ? "Duraklat: {0}" : "Çal: {0}", p.ad), html:c ? DUR : CAL, onclick:dene(async () => c ? ses.pause() : ac(p.id))}), el("div", {class:"pAd"}, ad, el("span", {}, `${T.havalar[p.hava]?.ad || ""} · ${sureYaz(p.sure)} · ${p.ozet.ton.split(" (")[0]}`)), el("button", {type:"button", class:"kalp", "aria-pressed":String(p.begeni), "aria-label":t("{0} müziğini beğen", p.ad), html:KALP, onclick:dene(async () => { p.begeni = !p.begeni; await api("duzelt", {id:p.id, begeni:p.begeni}); listeCiz(); })})),
      el("div", {class:"pAlt"}, kay, el("button", {type:"button", title:t("Soldaki ve ortadaki ayarları bu müziğinkine çevirir"), onclick:dene(async () => { const a = kopya(p.ist); delete a.tohum; D = {...D, ...a}; await ac(p.id, false); hepsi(); bildir(t("Bu müziğin ayarları yüklendi.")); })}, t("Ayarlarını yükle")), el("button", {type:"button", class:"sil", onclick:dene(async () => { if (silOnay !== p.id) { silOnay = p.id; listeCiz(); setTimeout(() => { if (silOnay === p.id) { silOnay = null; listeCiz(); } }, 4000); return; } silOnay = null; if (calan === p.id) { ses.pause(); ses.removeAttribute("src"); calan = null; $("#oynat").disabled = yerr.disabled = true; } if (secili === p.id) { secili = notalar = null; $("#koru").disabled = true; } await api("sil", {id:p.id}); parcalar = parcalar.filter(x => x.id !== p.id); listeCiz(); ciz(); })}, t(silOnay === p.id ? "Silinsin mi?" : "Sil"))), ...p.ozet.uyari.map(u => el("p", {class:"pUy"}, u))); })
    : [el("li", {class:"bos"}, t(listeSuz === "begeni" ? "Henüz beğendiğin müzik yok. Kalbe basınca burada toplanır." : listeSuz === "hava" ? "Bu havada müzik yapmadın." : "Yaptığın müzikler burada birikir."))]));
}
function sasirt() { for (const a of T.ayarlar) { if (D.sabit.includes(a.id) || ["ses_duzeyi", "dongu", "giris", "cikis", "konusma", "olcu"].includes(a.id)) continue; const b = T.havalar[D.hava].tam[a.id]; if (a.tur === "kaydirac" && Math.random() < .55) { const v = b + (Math.random() - .5) * (a.ust - a.alt) * (b === a.alt && ["ezgi_miktar", "uyumsuz"].includes(a.id) ? 0 : .4); D.ayar[a.id] = +(Math.round(Math.min(a.ust, Math.max(a.alt, v)) / a.adim) * a.adim).toFixed(2); } else D.ayar[a.id] = b; if (["desen", "akor_hizi", "bolum"].includes(a.id) && Math.random() < .4) D.ayar[a.id] = a.secenekler[Math.floor(Math.random() * a.secenekler.length)][0]; } hepsi(); bildir(t("Ayarlar havanın çevresinde karıştırıldı. Sabitlediklerine dokunulmadı.")); }

// ---------- kayıtlı ayarlar
const hazirlar = () => JSON.parse(localStorage.getItem("kavis.hazir") || "{}");
function hazirCiz(s = "") { $("#hazir").replaceChildren(el("option", {value:""}, t("Seç")), ...Object.keys(hazirlar()).map(k => el("option", {value:k, selected:k === s}, k))); $("#hazirSil").hidden = !s; }

// ---------- dil
function cevirSayfa() {
  const g = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (g.nextNode()) { const n = g.currentNode, m = n.data.trim(); if (m && n.parentElement.tagName !== "SCRIPT") n.data = n.data.replace(m, () => t(m)); }
  for (const e of document.querySelectorAll("[aria-label],[placeholder],[title]")) for (const a of ["aria-label", "placeholder", "title"]) if (e.hasAttribute(a)) e.setAttribute(a, t(e.getAttribute(a)));
  $("#dil").value = DIL; $("#dil").onchange = e => { localStorage.setItem("kavis.dil", e.target.value); location.reload(); };
}

(async () => {
  try { T = await api("tanim"); } catch { document.body.textContent = DIL === "tr" ? "Program yanıt vermiyor. Pencereyi kapatıp yeniden aç." : "Kavis is not responding. Close this window and open it again."; return; }
  cevirSayfa(); D = yeniDurum("gerilim"); try { const e = JSON.parse(localStorage.getItem("kavis.durum")); if (e && T.havalar[e.hava]) { D = {...D, ...e, ayar:{...T.havalar[e.hava].tam, ...e.ayar}, gorevler:{...D.gorevler, ...e.gorevler}}; D.yasak = D.yasak.filter(c => T.calgilar[c]); } } catch {}
  $("#adet").append(...[1, 2, 3, 4].map(n => el("button", {type:"button", role:"radio", "aria-checked":String(n === 1), onclick:e => { adet = n; [...$("#adet").children].forEach(b => b.setAttribute("aria-checked", String(b === e.target))); $("#bestele").textContent = n > 1 ? t("{0} müzik yap", n) : t("Müzik yap"); }}, String(n))));
  $("#bicimler").append(...Object.entries(BICIM).map(([ad, c]) => el("button", {type:"button", onclick:() => { D.cizgi = kopya(c); sNokta = 0; sakla(); ciz(); }}, t(ad))));
  $("#olayekle").append(...[["vurus", "Büyük vuruş"], ["sus", "Sessizlik"], ["kabarma", "Kabarma"]].map(([tur, ad]) => el("button", {type:"button", title:t("Müziğin o anda çaldığı yere, çalmıyorsa ortasına konur. Çizgisini sürükleyerek taşı, çift tıklayarak sil."), onclick:() => { D.olaylar.push({t:+(calan && ses.currentTime > .2 ? ses.currentTime : D.sure * (.5 + D.olaylar.length * .06 % .4)).toFixed(2), tur, sn:tur === "kabarma" ? 3 : 1.5}); sakla(); ciz(); bildir(t("{0} eklendi. Sürükleyerek taşı, çift tıklayarak sil. Müziği yeniden yapınca duyulur.", t(ad))); }}, t(ad))));
  $("#aciklama").append(...Object.entries(T.gorevler).map(([k, g]) => el("span", {}, el("i", {style:"background:" + RENK[k]}), g.ad)));
  $("#ara").oninput = () => { sekmelerCiz(); panelCiz(); }; $("#yalniz").onchange = panelCiz; $("#dk").onchange = $("#sn").onchange = sureOku; $("#sasirt").onclick = sasirt; $("#klasor").onclick = dene(() => api("klasor", {}));
  $("#sifirla").onclick = () => { const s = D.sure; D = yeniDurum(D.hava); D.sure = s; hepsi(); bildir(t("Bütün ayarlar havanın kendi haline döndü.")); };
  $("#lSuz").onclick = e => { if (!e.target.dataset.s) return; listeSuz = e.target.dataset.s; [...$("#lSuz").children].forEach(b => b.setAttribute("aria-pressed", String(b === e.target))); listeCiz(); };
  $("#hazirKaydet").onclick = () => { const h = hazirlar(), k = T.havalar[D.hava].ad; let n = 1; while (h[t("{0} ayarım {1}", k, n)]) n++; const ad = t("{0} ayarım {1}", k, n); h[ad] = D; localStorage.setItem("kavis.hazir", JSON.stringify(h)); hazirCiz(ad); bildir(t("“{0}” olarak kaydedildi.", ad)); };
  $("#hazir").onchange = e => { const h = hazirlar()[e.target.value]; $("#hazirSil").hidden = !h; if (h) { D = kopya(h); hepsi(); } }; $("#hazirSil").onclick = () => { const h = hazirlar(); delete h[$("#hazir").value]; localStorage.setItem("kavis.hazir", JSON.stringify(h)); hazirCiz(); };
  hazirCiz(); $("#cSes").oninput({target:$("#cSes")}); parcalar = await api("liste"); hepsi(); listeCiz(); await isBak(); document.body.dataset.hazir = "1"; const nab = () => fetch("/api/nabiz").catch(() => {}); nab(); setInterval(nab, 20000); addEventListener("pagehide", () => navigator.sendBeacon("/api/kapat", "{}"));
})();
