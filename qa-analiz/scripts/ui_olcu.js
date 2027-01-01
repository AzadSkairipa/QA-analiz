// UI ölçüsü: açıq səhifədə düymə, sahə və mətnləri ölçür. Klik etmir, heç nə yazmır və göndərmir, yalnız sürüşdürüb yerinə qaytarır.
// İstifadə: faylın mətnini brauzerin JavaScript alətində və ya konsolda işlət, Playwright-da page.evaluate(mətn).
// Nəticə namizəddir, hökm deyil: hər sətri ekranda gözlə təsdiqlə.
(() => {
  const LIMIT = 15, MAX = 400;
  const all = [];
  const walk = root => root.querySelectorAll("*").forEach(el => { all.push(el); if (el.shadowRoot) walk(el.shadowRoot); });
  walk(document);
  const css = el => getComputedStyle(el);
  const box = el => el.getBoundingClientRect();
  const parent = el => el.parentElement || (el.getRootNode() && el.getRootNode().host) || null;
  const chain = el => { const list = []; for (let n = el; n; n = parent(n)) list.push(n); return list; };
  const visible = el => {
    const r = box(el), s = css(el);
    if (r.width < 3 || r.height < 3 || s.visibility !== "visible" || s.display === "none") return false;
    for (let n = el; n; n = parent(n)) if (+css(n).opacity === 0) return false;
    return !el.closest("[aria-hidden=true]") || el.matches("button,a,input");
  };
  const clean = text => (text || "").replace(/\s+/g, " ").trim();
  const labels = el => el.labels ? clean([...el.labels].map(l => l.innerText).join(" ")) : "";
  const byId = el => clean((el.getAttribute("aria-labelledby") || "").split(/\s+/).map(id => id && document.getElementById(id) ? document.getElementById(id).innerText : "").join(" "));
  const label = el => clean(el.getAttribute("aria-label")) || byId(el) || labels(el) ||
    (/^(submit|button|reset)$/.test(el.type) && el.tagName === "INPUT" ? el.value : "") || clean(el.innerText) || clean(el.title) ||
    clean([...el.querySelectorAll("slot")].map(s => s.assignedNodes({ flatten: true }).map(n => n.textContent).join(" ")).join(" ")) ||
    clean([...el.querySelectorAll("img[alt],svg title")].map(i => i.alt || i.textContent).join(" "));
  const show = el => {
    const name = label(el) || clean(el.placeholder) || "";
    const r = box(el);
    const id = el.id ? "#" + el.id : el.classList && el.classList.length ? "." + el.classList[0] : "";
    return `${el.tagName.toLowerCase()}${id} "${name.slice(0, 40)}" ${Math.round(r.width)}×${Math.round(r.height)} @${Math.round(r.left + scrollX)},${Math.round(r.top + scrollY)}`;
  };
  const SEL = "button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=switch],[role=checkbox],[role=menuitem],[role=option]";
  const controls = all.filter(el => el.matches(SEL) && visible(el)).slice(0, MAX);
  const buttons = controls.filter(el => el.matches("button,[role=button],input[type=submit],input[type=button]"));
  const fields = controls.filter(el => el.matches("input:not([type=checkbox]):not([type=radio]):not([type=submit]):not([type=button]),select,textarea"));
  const out = {};
  const add = (key, text) => { (out[key] = out[key] || []).push(text); };
  const inText = el => el.tagName === "A" && css(el).display === "inline" && parent(el) && clean(parent(el).innerText).length > clean(el.innerText).length + 15;

  // Ölçü, ad, kənar
  const hit = el => el.matches("[type=checkbox],[type=radio]") && el.labels && el.labels[0] ? box(el.labels[0]) : box(el);
  const hits = new Map(controls.map(el => [el, hit(el)]));
  const small = r => r.width < 24 || r.height < 24;
  // Kiçik hədəfin mərkəzindəki 24 px dairə qonşu hədəfə toxunur
  const crowded = (el, r) => {
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    for (const [other, q] of hits) {
      if (other === el || other.contains(el) || el.contains(other)) continue;
      const far = small(q) ? Math.hypot(q.left + q.width / 2 - x, q.top + q.height / 2 - y) - 12
        : Math.hypot(Math.max(q.left - x, 0, x - q.right), Math.max(q.top - y, 0, y - q.bottom));
      if (far < 12) return true;
    }
    return false;
  };
  for (const el of controls) {
    const r = box(el), h = hits.get(el);
    const textLink = el.tagName === "A" && /\p{L}{2}/u.test(el.innerText || "");
    if (small(h) && !inText(el) && (!textLink || crowded(el, h))) add("kicik_24px", show(el));
    if (!/[\p{L}\p{N}]/u.test(label(el))) add(el.placeholder ? "yalniz_numune_metn" : "adsiz", show(el));
    if (r.right > innerWidth + 1 || r.left < -1) add("ekrandan_kenar", show(el));
  }
  if (document.documentElement.scrollWidth > innerWidth + 1) add("ufuqi_surusme", `${document.documentElement.scrollWidth} > ${innerWidth}`);

  // Üstü örtülü element: mərkəzində başqa element var
  const back = [scrollX, scrollY], moved = new Map();
  for (const el of controls) for (let n = parent(el); n; n = parent(n)) if (!moved.has(n)) moved.set(n, [n.scrollLeft, n.scrollTop]);
  for (const el of controls) {
    el.scrollIntoView({ block: "center", inline: "nearest", behavior: "instant" });
    const r = box(el), x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x < 0 || y < 0 || x >= innerWidth || y >= innerHeight) continue;
    const top = el.getRootNode().elementFromPoint(x, y);
    if (top && !chain(top).includes(el) && !chain(el).includes(top) && !(el.labels && [...el.labels].some(l => l.contains(top)))) add("ustu_ortulu", `${show(el)} ← ${show(top)}`);
  }
  moved.forEach(([x, y], n) => { n.scrollLeft = x; n.scrollTop = y; });
  scrollTo({ left: back[0], top: back[1], behavior: "instant" });

  // Parol sahəsinin yanında göz düyməsi
  for (const el of fields.filter(f => f.type === "password")) {
    let scope = el, eye = null;
    for (let i = 0; i < 3 && !eye; i++) {
      scope = parent(scope);
      if (!scope || scope.querySelectorAll("input:not([type=hidden]):not([type=checkbox])").length > 1) break;
      eye = [...scope.querySelectorAll("button,[role=button],svg,img,i,input[type=checkbox]")].find(n => visible(n) && !el.contains(n) && box(n).width <= 72 && (n.type !== "submit" || box(n).left > box(el).left + box(el).width / 2 && Math.abs(box(n).top + box(n).height / 2 - box(el).top - box(el).height / 2) < box(el).height / 2));
    }
    add(eye ? "parol_gozu_var_basib_yoxla" : "parol_gozu_yoxdur", show(el) + (eye ? " ← " + show(eye) : ""));
    if (eye) {
      const press = eye.closest("button");
      if (press && press.type === "submit" && press.form) add("goz_formani_gondere_biler", `${show(press)}: düymənin type="button" yazısı yoxdur`);
      const a = box(el), b = box(eye.closest("button,[role=button]") || eye);
      if (b.left < a.right && b.right > a.left && b.top < a.bottom && b.bottom > a.top && parseFloat(css(el).paddingRight) < a.right - b.left) add("goz_metnin_ustunde", show(el));
    }
  }

  // Kəsilən mətn, kiçik şrift, sınıq şəkil, klaviaturasız klik
  const own = el => clean([...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(" "));
  const texts = all.filter(el => !/^(SCRIPT|STYLE|NOSCRIPT|TITLE|OPTION)$/.test(el.tagName) && own(el) && visible(el));
  for (const el of texts) {
    const s = css(el);
    if (s.overflowX !== "visible" && el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 1 && !/auto|scroll/.test(s.overflowX)) add("kesilen_metn", `${show(el)} tam eni ${el.scrollWidth}`);
    else if (s.overflowY === "hidden" && el.scrollHeight > el.clientHeight + 2 && el.clientHeight > 1) add("kesilen_metn", `${show(el)} tam hündürlüyü ${el.scrollHeight}`);
    if (parseFloat(s.fontSize) < 12) add("kicik_srift_12px", `${show(el)} ${s.fontSize}`);
  }
  for (const el of buttons) {
    const range = document.createRange(); range.selectNodeContents(el);
    const t = range.getBoundingClientRect(), r = box(el);
    if (own(el) && css(el).overflowX === "visible" && (t.right > r.right + 1 || t.left < r.left - 1 || t.bottom > r.bottom + 1)) add("metn_duymeden_cixir", show(el));
  }
  for (const el of all) {
    if (el.tagName === "IMG" && el.complete && !el.naturalWidth && el.getAttribute("src")) add("siniq_sekil", show(el));
    if (el.tagName !== "LABEL" && css(el).cursor === "pointer" && visible(el) && !el.closest(SEL + ",label") && !(parent(el) && css(parent(el)).cursor === "pointer") && el.tabIndex < 0) add("klaviatura_ile_catilmir", show(el));
  }

  // Kontrast: yalnız tək rəngli fonda
  const pen = Object.assign(document.createElement("canvas"), { width: 1, height: 1 }).getContext("2d", { willReadFrequently: true });
  const rgb = color => { pen.clearRect(0, 0, 1, 1); pen.fillStyle = "#000"; pen.fillStyle = color; pen.fillRect(0, 0, 1, 1); const d = pen.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const mix = (top, under) => [0, 1, 2].map(i => top[i] * top[3] + under[i] * (1 - top[3]));
  const light = c => { const v = c.map(x => { x /= 255; return x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ground = el => {
    const layers = [];
    for (let n = el; n; n = parent(n)) {
      const s = css(n);
      if (s.backgroundImage !== "none") return null;
      const c = rgb(s.backgroundColor);
      if (c[3] > 0) layers.push(c);
      if (c[3] >= 0.999) break;
    }
    const dark = css(document.documentElement).colorScheme.startsWith("dark");
    return layers.reverse().reduce((base, c) => mix(c, base), dark ? [18, 18, 18] : [255, 255, 255]);
  };
  let skipped = 0;
  for (const el of texts) {
    if (el.closest("[disabled],[aria-disabled=true]")) continue;
    const bg = ground(el);
    if (!bg) { skipped++; continue; }
    const s = css(el), a = light(mix(rgb(s.color), bg)), b = light(bg);
    const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05), size = parseFloat(s.fontSize);
    const need = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700) ? 3 : 4.5;
    if (ratio < need) add("zeif_kontrast", `${show(el)} ${ratio.toFixed(2)}:1, norma ${need}:1`);
  }

  // Yerləşmə: məsafə, hündürlük və kənar xətti
  const DANGER = /(^|[^\p{L}])(sil|silin|ləğv et|dayandır|çıxar|delete|remove|discard|удалить|sıfırla|reset)([^\p{L}]|$)/iu;
  for (let i = 0; i < buttons.length; i++) for (let j = i + 1; j < buttons.length; j++) {
    const a = buttons[i], b = buttons[j];
    if (a.contains(b) || b.contains(a)) continue;
    const p = box(a), q = box(b);
    const dx = Math.max(p.left, q.left) - Math.min(p.right, q.right), dy = Math.max(p.top, q.top) - Math.min(p.bottom, q.bottom);
    if (dx > 0 && dy > 0) continue;
    const gap = Math.max(dx, dy), pair = `${show(a)} | ${show(b)} ara ${Math.round(gap)} px`;
    if (gap < 0) add("ust_uste_dusen", pair);
    else if (gap < 16 && DANGER.test(label(a)) !== DANGER.test(label(b))) add("tehlukeli_duyme_yaxin", pair);
    else if (gap < 4 && parent(a) === parent(b) && !a.matches("[role=tab]")) add("cox_yaxin", pair);
    if (parent(a) === parent(b) && dy < 0 && dx >= 0 && dx < 40) {
      const h = Math.abs(p.height - q.height), c = Math.abs(p.top + p.height / 2 - q.top - q.height / 2);
      if ((h > 1 && h <= 8) || (c > 1 && c <= 8)) add("eyni_setirde_ferqli", `${pair}, hündürlük fərqi ${h.toFixed(0)}, mərkəz fərqi ${c.toFixed(0)}`);
    }
  }
  const forms = new Map();
  fields.forEach(f => { const k = f.form || document.body; forms.set(k, [...(forms.get(k) || []), f]); });
  forms.forEach(list => {
    for (let i = 1; i < list.length; i++) {
      const p = box(list[i - 1]), q = box(list[i]);
      if (q.top < p.bottom) continue;
      const l = Math.abs(p.left - q.left), w = Math.abs(p.right - q.right);
      if ((l > 1 && l <= 16) || (l <= 1 && w > 1 && w <= 16)) add("sahe_xetti_pozulub", `${show(list[i - 1])} | ${show(list[i])} sol ${l.toFixed(0)}, sağ ${w.toFixed(0)} px`);
    }
  });

  // Üslub: eyni ad fərqli görünür, düymə üslublarının sayı
  const style = el => { const s = css(el); return [s.backgroundColor, s.color, s.borderRadius, s.fontSize, Math.round(box(el).height) + "px"].join(" / "); };
  const names = new Map(), styles = new Map();
  for (const el of buttons.filter(b => !b.disabled)) {
    const n = clean(el.innerText || el.value).toLowerCase(), s = style(el);
    styles.set(s, (styles.get(s) || 0) + 1);
    if (/\p{L}{2}/u.test(n)) names.set(n, (names.get(n) || new Set()).add(s));
  }
  names.forEach((set, n) => { if (set.size > 1) add("eyni_ad_ferqli_uslub", `"${n}": ${[...set].join("  ≠  ")}`); });

  const result = { ekran: `${innerWidth}×${innerHeight}`, element: controls.length, duyme: buttons.length, sahe: fields.length, duyme_uslubu: styles.size };
  if (controls.length === MAX) result.qeyd = `yalnız ilk ${MAX} element ölçülüb`;
  if (skipped) result.kontrast_olculmedi = `${skipped} mətn (şəkil və ya qradiyent fon)`;
  const frames = all.filter(el => el.tagName === "IFRAME" && visible(el)).length;
  if (frames) result.iframe_baxilmadi = frames;
  for (const key of Object.keys(out)) { const list = [...new Set(out[key])]; result[key] = { say: list.length, siyahi: list.slice(0, LIMIT) }; }
  result.siyahi = controls.slice(0, 80).map(show);
  return JSON.stringify(result, null, 1);
})()
