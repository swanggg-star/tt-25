<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ТТ-25 • СГФК</title>
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="ТТ-25">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://w3.org' viewBox='0 0 100 100'><rect width='100' height='100' rx='24' fill='%23ff3b4e'/><text x='50' y='63' font-family='sans-serif' font-weight='900' font-size='34' fill='white' text-anchor='middle'>ТТ-25</text></svg>">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:-apple-system,Segoe UI,Roboto,sans-serif}
body{min-height:100vh;background:#09090b;background-image:radial-gradient(circle at 85% 10%,rgba(255,59,78,.22),transparent 42%),radial-gradient(circle at 15% 85%,rgba(130,20,45,.16),transparent 45%);color:#f4f4f6;padding:24px 16px 50px;display:flex;justify-content:center}
.wrap{width:100%;max-width:700px}
.head{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:20px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:14px}
.badge{background:linear-gradient(135deg,#ff3b4e,#c81d32);font-weight:800;font-size:19px;padding:10px 16px;border-radius:14px;box-shadow:0 6px 24px rgba(255,59,78,.35)}
.brand h1{font-size:20px;font-weight:700}
.sub{font-size:13px;color:#8e8e98;margin-top:2px;font-variant-numeric:tabular-nums}
.link{background:rgba(24,24,29,.85);border:1px solid rgba(255,255,255,.1);color:#fff;padding:9px 14px;border-radius:12px;font-size:13px;font-weight:600;text-decoration:none}
.link:hover{border-color:#ff3b4e}
.nav{display:flex;gap:8px;background:rgba(18,18,22,.9);padding:6px;border-radius:14px;border:1px solid rgba(255,255,255,.08);margin-bottom:20px}
.nbtn{flex:1;background:transparent;border:none;color:#8e8e98;padding:10px;border-radius:10px;font-size:14px;font-weight:600;cursor:pointer}
.nbtn.act{background:#26262e;color:#fff}
.hero{background:rgba(24,24,29,.85);border:1px solid rgba(255,59,78,.28);border-radius:20px;padding:22px;margin-bottom:20px}
.htop{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.pill{display:inline-flex;align-items:center;gap:7px;font-size:11px;font-weight:700;text-transform:uppercase;padding:5px 11px;border-radius:8px;margin-bottom:10px;background:rgba(255,59,78,.15);color:#ff3b4e}
.pill.live{background:rgba(50,215,75,.15);color:#32d74b}
.dot{width:7px;height:7px;border-radius:50%;background:currentColor}
.hsubj{font-size:22px;font-weight:800;margin-bottom:4px}
.hright{display:flex;align-items:center;gap:14px}
.tlbl{font-size:11px;color:#8e8e98;text-transform:uppercase;text-align:right;margin-bottom:2px}
.tval{font-size:26px;font-weight:800;font-variant-numeric:tabular-nums}
.cab{background:#131317;border:1px solid rgba(255,59,78,.3);border-radius:14px;padding:10px 16px;text-align:center;min-width:76px}
.cab span{display:block;font-size:10px;color:#8e8e98;font-weight:700;margin-bottom:2px}
.cab strong{font-size:22px;color:#fff}
.pwrap{margin-top:16px;display:none}
.pbar{width:100%;height:6px;background:rgba(255,255,255,.08);border-radius:99px;overflow:hidden}
.pfill{height:100%;width:0%;background:linear-gradient(90deg,#32d74b,#5ee875);border-radius:99px}
.pinfo{display:flex;justify-content:space-between;font-size:11px;color:#8e8e98;margin-top:6px}
.days{display:flex;gap:8px;margin-bottom:16px;overflow-x:auto;padding-bottom:4px}
.dbtn{flex:1;min-width:74px;background:rgba(24,24,29,.85);border:1px solid rgba(255,255,255,.08);color:#8e8e98;padding:11px 8px;border-radius:12px;font-size:13px;font-weight:700;cursor:pointer;white-space:nowrap}
.dbtn.act{background:#ff3b4e;border-color:#ff3b4e;color:#fff;box-shadow:0 4px 16px rgba(255,59,78,.35)}
.card{background:rgba(24,24,29,.85);border:1px solid rgba(255,255,255,.08);border-radius:16px;padding:16px 18px;margin-bottom:10px;cursor:pointer;transition:border-color .15s}
.card:hover{border-color:rgba(255,59,78,.45)}
.card.now{border-color:#32d74b;background:linear-gradient(90deg,rgba(50,215,75,.12),rgba(24,24,29,.88))}
.ctop{display:flex;justify-content:space-between;align-items:center;gap:14px}
.cleft{display:flex;align-items:center;gap:14px}
.num{width:38px;height:38px;border-radius:11px;background:rgba(255,59,78,.14);color:#ff3b4e;font-weight:800;font-size:16px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.card.now .num{background:rgba(50,215,75,.16);color:#32d74b}
.ctime{font-size:12px;font-weight:700;color:#ff3b4e;margin-bottom:3px}
.card.now .ctime{color:#32d74b}
.csubj{font-size:17px;font-weight:700;margin-bottom:3px}
.ccab{background:#131317;border:1px solid rgba(255,255,255,.08);padding:8px 14px;border-radius:11px;font-weight:700;font-size:14px;white-space:nowrap}
.ntext{margin-top:10px;padding:8px 12px;background:rgba(255,59,78,.12);border-left:3px solid #ff3b4e;border-radius:8px;font-size:13px;color:#f4f4f6}
.nbox{margin-top:12px;display:flex;gap:8px}
.ninp{flex:1;background:#131317;border:1px solid rgba(255,255,255,.15);color:#fff;padding:9px 12px;border-radius:10px;font-size:13px;outline:none}
.ninp:focus{border-color:#ff3b4e}
.nsave{background:#ff3b4e;color:#fff;border:none;padding:9px 14px;border-radius:10px;font-weight:700;font-size:13px;cursor:pointer}
.sec{display:none}
.sec.act{display:block}
.bcard{background:rgba(24,24,29,.85);border:1px solid rgba(255,255,255,.08);border-radius:18px;padding:20px;margin-bottom:14px}
.bcard h3{font-size:16px;color:#ff3b4e;margin-bottom:14px}
.brow{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.05);font-size:14px}
.brow:last-child{border-bottom:none}
</style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <div class="brand">
      <div class="badge">ТТ-25</div>
      <div><h1>Расписание СГФК</h1><div class="sub" id="clock">Новосибирск (UTC+7)</div></div>
    </div>
    <a class="link" href="https://sibgeomet.ru" target="_blank">Сайт СГФК ↗</a>
  </div>
  <div class="nav">
    <button class="nbtn act" id="b1">📅 Расписание пар</button>
    <button class="nbtn" id="b2">🔔 Расписание звонков</button>
  </div>
  <div id="s1" class="sec act">
    <div class="hero">
      <div class="htop">
        <div>
          <div class="pill" id="pill"><span class="dot"></span> <span id="stxt">Загрузка</span></div>
          <div class="hsubj" id="hsubj">—</div>
          <div class="sub" id="hmeta">—</div>
        </div>
        <div class="hright" id="hright">
          <div><div class="tlbl" id="tlbl">Осталось</div><div class="tval" id="tval">00:00:00</div></div>
          <div class="cab"><span>КАБ</span><strong id="hcab">—</strong></div>
        </div>
      </div>
      <div class="pwrap" id="pwrap">
        <div class="pbar"><div class="pfill" id="pfill"></div></div>
        <div class="pinfo"><span id="p1">00:00</span><span id="pp">0%</span><span id="p2">00:00</span></div>
      </div>
    </div>
    <div class="days" id="daysBar"></div>
    <div id="list"></div>
  </div>
  <div id="s2" class="sec">
    <div class="bcard">
      <h3>Понедельник – Пятница (основное)</h3>
      <div class="brow"><span>1 пара</span><b>08:00 – 09:40</b></div>
      <div class="brow"><span>2 пара</span><b>09:50 – 11:30</b></div>
      <div class="brow"><span>Обеденный перерыв</span><b>11:30 – 12:10</b></div>
      <div class="brow"><span>3 пара</span><b>12:10 – 13:50</b></div>
      <div class="brow"><span>4 пара</span><b>14:00 – 15:40</b></div>
      <div class="brow"><span>5 пара</span><b>15:50 – 17:30</b></div>
      <div class="brow"><span>6 пара</span><b>17:40 – 19:20</b></div>
    </div>
    <div class="bcard">
      <h3>Суббота (сокращённые пары)</h3>
      <div class="brow"><span>1 пара</span><b>08:00 – 09:00</b></div>
      <div class="brow"><span>2 пара</span><b>09:10 – 10:10</b></div>
      <div class="brow"><span>3 пара</span><b>10:30 – 11:30</b></div>
      <div class="brow"><span>4 пара</span><b>11:40 – 12:40</b></div>
    </div>
  </div>
</div>
<script>
const reg = new Map([[1,{s:"08:00",e:"09:40"}],[2,{s:"09:50",e:"11:30"}],[3,{s:"12:10",e:"13:50"}],[4,{s:"14:00",e:"15:40"}],[5,{s:"15:50",e:"17:30"}],[6,{s:"17:40",e:"19:20"}]]);
const sat = new Map([[1,{s:"08:00",e:"09:00"}],[2,{s:"09:10",e:"10:10"}],[3,{s:"10:30",e:"11:30"}],[4,{s:"11:40",e:"12:40"}]]);
const daysRu = ["Воскресенье","Понедельник","Вторник","Среда","Четверг","Пятница","Суббота"];
const nsk = () => new Date(Date.now() + (new Date().getTimezoneOffset() + 420) * 60000);
const ptime = (s, b) => { const a = s.split(":").map(Number); const d = new Date(b); d.setHours(a.at(0), a.at(1), 0, 0); return d; };
const pad = n => String(n).padStart(2, "0");
const el = (t, c, txt) => { const e = document.createElement(t); if(c) e.className = c; if(txt !== undefined) e.textContent = txt; return e; };
const isoToday = d => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());

let notes = JSON.parse(localStorage.getItem("tt25_notes") || "{}");
let editKey = null;

let scheduleList = [
  {date:"2026-12-18", dow:5, label:"Пт 18.12", lessons:[
    {n:1,s:"Электротехника",r:"12",t:"Садовский С.В."},
    {n:2,s:"Основы фин грамот",r:"общ",t:"Авдоченко И.Н."},
    {n:3,s:"МДК.02.01 Р. 4",r:"общ",t:"Кравченко А.А."}
  ]},
  {date:"2026-12-19", dow:6, label:"Сб 19.12", lessons:[
    {n:1,s:"МДК.02.01 Р. 4",r:"общ",t:"Кравченко А.А."},
    {n:2,s:"Геология",r:"15",t:"Коржавин Л.Д."},
    {n:3,s:"История России",r:"33",t:"Вараксин М.С."},
    {n:4,s:"МДК.01.01 Р. 1",r:"1",t:"Прыгов А.А."}
  ]},
  {date:"2026-12-21", dow:1, label:"Пн 21.12", lessons:[
    {n:1,s:"Геология",r:"15",t:"Коржавин Л.Д."},
    {n:2,s:"МДК.02.01 Р. 4",r:"общ",t:"Кравченко А.А."},
    {n:3,s:"Физическая культура",r:"зал",t:"Гуляев С.Н."}
  ]},
  {date:"2026-12-22", dow:2, label:"Вт 22.12", lessons:[
{n:2,s:"МДК.02.01 Р. 4",r:"общ",t:"Кравченко А.А."},
{n:3,s:"МДК.01.01 Р. 1",r:"1",t:"Прыгов А.А."},
{n:4,s:"История России",r:"33",t:"Вараксин М.С."}
]}
];
let selectedIdx = 0;
document.getElementById("b1").onclick = function(){ this.classList.add("act"); document.getElementById("b2").classList.remove("act"); document.getElementById("s1").classList.add("act"); document.getElementById("s2").classList.remove("act"); };
document.getElementById("b2").onclick = function(){ this.classList.add("act"); document.getElementById("b1").classList.remove("act"); document.getElementById("s2").classList.add("act"); document.getElementById("s1").classList.remove("act"); };
function buildButtons() {
const bar = document.getElementById("daysBar");
bar.innerHTML = "";
scheduleList.forEach((item, idx) => {
const btn = el("button", idx === selectedIdx ? "dbtn act" : "dbtn", item.label);
btn.onclick = () => { editKey = null; render(idx); };
bar.append(btn);
});
}
function render(idx) {
if (idx < 0 || idx >= scheduleList.length) idx = 0;
selectedIdx = idx;
document.querySelectorAll(".dbtn").forEach((b, i) => b.classList.toggle("act", i === idx));
const box = document.getElementById("list");
box.innerHTML = "";
const item = scheduleList.at(idx);
if (!item) return;
const b = item.dow === 6 ? sat : reg;
const now = nsk();
const isToday = item.date === isoToday(now);
item.lessons.forEach(x => {
const t = b.get(x.n) || {s:"00:00", e:"00:00"};
const isNow = isToday && now >= ptime(t.s, now) && now <= ptime(t.e, now);
const key = item.date + "_" + x.n;
const savedNote = notes[key] || "";
const c = el("div", isNow ? "card now" : "card");
const top = el("div", "ctop");
const l = el("div", "cleft");
const inf = el("div");
inf.append(
el("div", "ctime", t.s + " – " + t.e + (isNow ? " • Идёт сейчас" : "")),
el("div", "csubj", x.s),
el("div", "sub", x.t)
);
l.append(el("div", "num", String(x.n)), inf);
top.append(l, el("div", "ccab", "каб. " + x.r));
c.append(top);
if (savedNote && editKey !== key) {
c.append(el("div", "ntext", "📝 " + savedNote));
}
if (editKey === key) {
const nbox = el("div", "nbox");
const inp = el("input", "ninp");
inp.placeholder = "Домашка или заметка (оставь пустым, чтобы удалить)";
inp.value = savedNote;
inp.onclick = e => e.stopPropagation();
const saveFn = () => {
const val = inp.value.trim();
if (val) notes[key] = val; else delete notes[key];
localStorage.setItem("tt25_notes", JSON.stringify(notes));
editKey = null;
render(selectedIdx);
};
inp.onkeydown = e => { if (e.key === "Enter") saveFn(); };
const btn = el("button", "nsave", "ОК");
btn.onclick = e => { e.stopPropagation(); saveFn(); };
nbox.append(inp, btn);
c.append(nbox);
setTimeout(() => inp.focus(), 10);
}
c.onclick = () => {
editKey = (editKey === key) ? null : key;
render(selectedIdx);
};
box.append(c);
});
}
function tick() {
const now = nsk();
const d = now.getDay();
const todayStr = isoToday(now);
document.getElementById("clock").textContent = daysRu.at(d) + " • " + pad(now.getHours()) + ":" + pad(now.getMinutes()) + ":" + pad(now.getSeconds()) + " (НСК)";
const todayItem = scheduleList.find(item => item.date === todayStr);
const b = d === 6 ? sat : reg;
const arr = todayItem ? todayItem.lessons.map(x => {
const t = b.get(x.n);
return {...x, bs:t.s, be:t.e, st:ptime(t.s, now), en:ptime(t.e, now)};
}) : new Array();
const nx = arr.find(x => x.en > now);
const pill = document.getElementById("pill");
const hr = document.getElementById("hright");
const pw = document.getElementById("pwrap");
if (!nx) {
pill.className = "pill";
document.getElementById("stxt").textContent = d === 0 ? "Выходной" : "Пары закончились";
document.getElementById("hsubj").textContent = "На сегодня занятий больше нет 🎉";
document.getElementById("hmeta").textContent = "Нажмите на любую пару ниже, чтобы добавить заметку";
hr.style.display = "none";
pw.style.display = "none";
} else {
hr.style.display = "flex";
const isNow = now >= nx.st && now <= nx.en;
pill.className = isNow ? "pill live" : "pill";
document.getElementById("stxt").textContent = isNow ? ("Идёт " + nx.n + " пара") : ("Следующая (" + nx.n + " пара)");
document.getElementById("hsubj").textContent = nx.s;
document.getElementById("hmeta").textContent = nx.bs + " – " + nx.be + " • " + nx.t;
document.getElementById("tlbl").textContent = isNow ? "До конца" : "До начала";
document.getElementById("hcab").textContent = nx.r;
const sec = Math.max(0, Math.floor(((isNow ? nx.en : nx.st) - now) / 1000));
document.getElementById("tval").textContent = pad(Math.floor(sec/3600)) + ":" + pad(Math.floor((sec%3600)/60)) + ":" + pad(sec%60);
if (isNow) {
pw.style.display = "block";
const pct = Math.min(100, Math.max(0, Math.round(((now - nx.st) / (nx.en - nx.st)) * 100)));
document.getElementById("pfill").style.width = pct + "%";
document.getElementById("p1").textContent = nx.bs;
document.getElementById("pp").textContent = "Прошло " + pct + "%";
document.getElementById("p2").textContent = nx.be;
} else {
pw.style.display = "none";
}
}
}
function initSchedule(list) {
const todayStr = isoToday(nsk());
const filtered = list.filter(item => item.date >= todayStr);
if (filtered.length > 0) scheduleList = filtered;
const todayIdx = scheduleList.findIndex(item => item.date === todayStr);
selectedIdx = todayIdx >= 0 ? todayIdx : 0;
buildButtons();
render(selectedIdx);
tick();
}
initSchedule(scheduleList);
setInterval(() => { tick(); if(nsk().getSeconds() === 0 && !editKey) render(selectedIdx); }, 1000);
fetch("schedule.json?v=" + Date.now())
.then(r => r.json())
.then(json => {
if (json && Array.isArray(json.schedule) && json.schedule.length > 0) {
initSchedule(json.schedule);
}
})
.catch(() => {});
