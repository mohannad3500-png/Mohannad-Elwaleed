(function(){
var M = window.MHN || {};
/* Booking link: paste your Calendly or Google Calendar appointment-page URL here.
   While it is empty, "Book a time" buttons open the contact form instead. */
var BOOKING = "";
if (BOOKING) document.querySelectorAll("[data-book]").forEach(function(el){ el.href = BOOKING; el.target = "_blank"; el.rel = "noopener"; });
function $(id){ return document.getElementById(id); }
/* Mobile menu */
var mb = $("menu-btn"), nav = $("nav");
if (mb && nav) mb.addEventListener("click", function(){ var o = nav.classList.toggle("open"); mb.setAttribute("aria-expanded", o); });

/* Consent + Google Analytics 4 (loads only after consent) */
var KEY = "mhn-consent", GA = M.ga, gaLoaded = false;
function store(v){ try { localStorage.setItem(KEY, v); } catch(e){} }
function read(){ try { return localStorage.getItem(KEY); } catch(e){ return null; } }
window.dataLayer = window.dataLayer || [];
window.gtag = function(){ dataLayer.push(arguments); };
gtag("consent", "default", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
function loadGA(){
  if (gaLoaded || !GA || GA.indexOf("XXXX") > -1) return;
  gaLoaded = true;
  gtag("consent", "update", { analytics_storage: "granted" });
  var s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA;
  document.head.appendChild(s);
  gtag("js", new Date()); gtag("config", GA);
}
var banner = $("consent");
function show(){ if (banner) banner.hidden = false; }
function hide(){ if (banner) banner.hidden = true; }
var choice = read();
if (choice === "granted") loadGA(); else if (choice !== "denied") show();
if ($("consent-yes")) $("consent-yes").addEventListener("click", function(){ store("granted"); hide(); loadGA(); });
if ($("consent-no")) $("consent-no").addEventListener("click", function(){ store("denied"); hide(); gtag("consent", "update", { analytics_storage: "denied" }); });
if ($("cookie-settings")) $("cookie-settings").addEventListener("click", show);

/* Lead tracking: WhatsApp, email and CTA clicks */
function track(name, params){ try { gtag("event", name, params || {}); } catch(e){} }
document.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest("a[href]");
  if (!a) return;
  var h = a.getAttribute("href") || "";
  if (h.indexOf("wa.me") > -1) track("contact_whatsapp", { location: a.getAttribute("data-track") || "link", page: location.pathname });
  else if (h.indexOf("mailto:") === 0) track("contact_email", { page: location.pathname });
  else if (a.getAttribute("data-track")) track("cta_click", { location: a.getAttribute("data-track") });
});

/* Enquiry form: prepares a message the visitor sends by WhatsApp or email */
var form = $("enquiry");
if (form) form.addEventListener("submit", function(e){
  e.preventDefault();
  var f = M.form, L = M.labels;
  function v(id){ return $(id).value.trim(); }
  var name=v("in-name"), email=v("in-email"), phone=v("in-phone"), need=$("in-need").value, dest=v("in-dest"), nat=v("in-nat"), res=v("in-res"), msg=v("in-msg"), consent=$("in-consent").checked;
  function setErr(id, bad){ $(id).classList.toggle("invalid", bad); }
  var noContact = !email && !phone;
  setErr("f-name", !name); setErr("f-email", noContact); setErr("f-phone", noContact); setErr("f-need", !need); setErr("f-consent", !consent);
  var bad = form.querySelector(".invalid input, .invalid select, .check.invalid input");
  if (bad) { bad.focus(); $("result").classList.remove("show"); return; }
  var lines = [L.intro, "", L.name + ": " + name];
  if (email) lines.push(L.email + ": " + email);
  if (phone) lines.push(L.phone + ": " + phone);
  lines.push(L.need + ": " + need);
  if (dest) lines.push(L.dest + ": " + dest);
  if (nat) lines.push(L.nat + ": " + nat);
  if (res) lines.push(L.res + ": " + res);
  if (msg) lines.push("", L.msg + ": " + msg);
  var text = lines.join("\n");
  $("result-text").textContent = text;
  $("send-wa").href = M.wa + "?text=" + encodeURIComponent(text);
  $("send-wa").setAttribute("data-track", "form_whatsapp");
  $("send-mail").href = "mailto:" + M.email + "?subject=" + encodeURIComponent(L.subject + " - " + name) + "&body=" + encodeURIComponent(text);
  var r = $("result"); r.classList.add("show");
  track("generate_lead", { method: "enquiry_form", need: need });
  var cb = $("copy-btn"); cb.textContent = f.copy;
  cb.onclick = function(){
    try { navigator.clipboard.writeText(text).then(function(){ cb.textContent = f.copied; }, function(){ cb.textContent = f.copyFail; }); }
    catch(err){ cb.textContent = f.copyFail; }
  };
  r.scrollIntoView({ behavior: "smooth", block: "nearest" });
});
})();

(function(){
function $(id){ return document.getElementById(id); }
var KEY = "mhn-shortlist", M = window.MHN || {};
function getList(){ try { return JSON.parse(localStorage.getItem(KEY) || "[]"); } catch(e){ return []; } }
function setList(a){ try { localStorage.setItem(KEY, JSON.stringify(a)); } catch(e){} }
var mem = getList();
function list(){ return mem; }
function names(){ var out = {}; document.querySelectorAll(".pcard").forEach(function(c){ out[c.dataset.id] = c.dataset.name; }); return out; }
function render(){
  var a = list(), n = a.length;
  document.querySelectorAll("[data-saved-count]").forEach(function(el){ el.textContent = n; });
  document.querySelectorAll(".save").forEach(function(b){
    var on = a.indexOf(b.dataset.id) > -1;
    b.setAttribute("aria-pressed", on); b.querySelector("span").textContent = on ? b.dataset.lSaved : b.dataset.lSave;
  });
  var ul = $("sl-list"); if (!ul) return;
  var nm = names(); ul.innerHTML = "";
  a.forEach(function(id){ if (!nm[id]) return; var li = document.createElement("li"); li.textContent = nm[id];
    var x = document.createElement("button"); x.type = "button"; x.setAttribute("aria-label", "Remove"); x.textContent = "×";
    x.onclick = function(){ toggle(id); }; li.appendChild(x); ul.appendChild(li); });
  $("sl-none").hidden = n > 0; $("sl-send").hidden = n === 0;
  if (n) $("sl-send").href = M.wa + "?text=" + encodeURIComponent(M.greet + M.shortMsg + "\n" + a.filter(function(id){return nm[id];}).map(function(id){ return "- " + nm[id]; }).join("\n"));
  if ($("f-saved") && $("f-saved").checked) filter();
}
function toggle(id){ var a = list(), i = a.indexOf(id); if (i > -1) a.splice(i, 1); else { a.push(id); try { gtag("event", "shortlist_add", { programme: id }); } catch(e){} } mem = a; setList(a); render(); }
document.addEventListener("click", function(e){ var b = e.target.closest && e.target.closest(".save"); if (b) toggle(b.dataset.id); });

/* Dropdown (touch + keyboard) */
document.querySelectorAll(".dd-btn").forEach(function(btn){
  btn.addEventListener("click", function(){ var dd = btn.parentElement, o = dd.classList.toggle("open"); btn.setAttribute("aria-expanded", o); });
});
document.addEventListener("keydown", function(e){ if (e.key === "Escape") document.querySelectorAll(".dd.open").forEach(function(d){ d.classList.remove("open"); }); });

/* Finder */
var grid = $("f-grid");
function val(name){ var r = document.querySelector('input[name="' + name + '"]:checked'); return r ? r.value : "all"; }
function filter(){
  if (!grid) return;
  var q = ($("f-search").value || "").trim().toLowerCase(), lv = val("level"), fd = val("field"), only = $("f-saved").checked, a = list(), shown = 0, cards = [].slice.call(grid.children);
  cards.forEach(function(c){
    var ok = (lv === "all" || c.dataset.level === lv) && (fd === "all" || (" " + c.dataset.fields + " ").indexOf(" " + fd + " ") > -1) && (!q || c.dataset.search.indexOf(q) > -1) && (!only || a.indexOf(c.dataset.id) > -1);
    c.hidden = !ok; if (ok) shown++;
  });
  var s = $("f-sort").value;
  cards.sort(function(x, y){
    if (s === "short") return x.dataset.mo - y.dataset.mo || x.dataset.lo - y.dataset.lo;
    if (s === "long") return y.dataset.mo - x.dataset.mo || x.dataset.lo - y.dataset.lo;
    if (s === "az") return x.dataset.name.localeCompare(y.dataset.name, document.documentElement.lang);
    return x.dataset.lo - y.dataset.lo;
  }).forEach(function(c){ grid.appendChild(c); });
  $("f-count").textContent = $("f-count").dataset.tpl.replace("{n}", shown).replace("{t}", cards.length);
  $("f-empty").hidden = shown > 0;
}
if (grid) {
  var params; try { params = new URLSearchParams(location.search); } catch(e){ params = null; }
  var lvq = params && params.get("level");
  if (lvq) { var r = document.querySelector('input[name="level"][value="' + lvq + '"]'); if (r) r.checked = true; }
  document.querySelectorAll('.fpanel input, #f-sort').forEach(function(el){ el.addEventListener("input", filter); el.addEventListener("change", filter); });
  $("f-clear").addEventListener("click", function(){ $("f-search").value = ""; document.querySelector('input[name="level"][value="all"]').checked = true; document.querySelector('input[name="field"][value="all"]').checked = true; $("f-saved").checked = false; $("f-sort").value = "level"; filter(); });
  if (window.matchMedia && window.matchMedia("(max-width:900px)").matches) { var fb = document.querySelector(".fbox"); if (fb) fb.open = false; }
  filter();
}
render();
})();

(function(){
var grid = document.getElementById("vgrid");
if (grid) document.querySelectorAll(".vtab").forEach(function(tab){
  tab.addEventListener("click", function(){
    document.querySelectorAll(".vtab").forEach(function(x){ x.setAttribute("aria-selected", x === tab); });
    var c = tab.dataset.cat;
    grid.querySelectorAll(".vcard").forEach(function(card){ card.hidden = !(c === "all" || card.dataset.cat === c); });
  });
});
var pk = document.getElementById("picker"), D = window.MHN_DEST, M = window.MHN || {};
if (pk && D) pk.addEventListener("submit", function(e){
  e.preventDefault();
  var c = document.getElementById("pk-dest").value, pass = document.getElementById("pk-pass").value, box = document.getElementById("pk-result");
  if (!c) { document.getElementById("pk-dest").focus(); return; }
  var d = D.data[c], msg = d.msg + (pass || "");
  box.innerHTML = '<img alt="" src="' + d.img + '"><div><h3>' + D.result.h + ': ' + d.n + '</h3><p>' + d.type + ' · ' + d.via + '</p><p><b>' + d.help + '</b></p></div><div class="btn-row"><a class="btn btn-wa btn-sm" target="_blank" rel="noopener" data-track="picker_ask" href="' + M.wa + '?text=' + encodeURIComponent(msg) + '">' + D.result.wa + '</a><a class="btn btn-ghost btn-sm" href="' + d.url + '">' + D.result.more + '</a></div>';
  box.hidden = false;
  try { gtag("event", "visa_picker", { destination: c, passport: pass }); } catch(err){}
});
})();
