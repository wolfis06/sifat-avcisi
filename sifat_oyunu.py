# -*- coding: utf-8 -*-
"""
Sıfat Avcısı - Türkçe sıfat oyunu üreticisi (v2: yeni görünüm, ses ve animasyon)

Spyder'da çalıştır (F5). Bu dosya, aynı klasörde oyunun kendisi olan
index.html dosyasını üretir. index.html'i GitHub'a yükleyip
GitHub Pages ile yayınlayabilirsin.

Yeni cümle eklemek için aşağıdaki CUMLELER listesine satır eklemen yeterli:
    (cümle, sıfat, tür, açıklama)
Tür şunlardan biri olmalı: niteleme, belirtme, sayi, belgisiz, soru
Her cümlede yalnızca BİR sıfat olmasına dikkat et (kelime bulma modu için).

Sesler dış dosya gerektirmez; tarayıcıda Web Audio ile üretilir.
"""

import json
import os

# ----------------------------------------------------------------------
# VERİ
# ----------------------------------------------------------------------
TURLER = {
    "niteleme": {
        "ad": "Niteleme",
        "aciklama": "Varlıkların rengini, biçimini, durumunu bildirir (nasıl?).",
        "renk": "#e76f51",
    },
    "belirtme": {
        "ad": "Belirtme",
        "aciklama": "Varlıkları işaret yoluyla gösterir (bu, şu, o).",
        "renk": "#2a9d8f",
    },
    "sayi": {
        "ad": "Sayı",
        "aciklama": "Varlıkların sayısını, sırasını veya kesrini bildirir.",
        "renk": "#3d7ea6",
    },
    "belgisiz": {
        "ad": "Belgisiz",
        "aciklama": "Varlıkların belirsiz sayı veya miktarını bildirir.",
        "renk": "#8e5ea2",
    },
    "soru": {
        "ad": "Soru",
        "aciklama": "Varlıklar hakkında soru sorar (hangi, kaç, nasıl).",
        "renk": "#d4a017",
    },
}

CUMLELER = [
    # niteleme
    ("Kırmızı elbise çok yakışmış.", "Kırmızı", "niteleme", "Renk bildiriyor."),
    ("Soğuk çorba içmeyi sevmem.", "Soğuk", "niteleme", "Durum bildiriyor."),
    ("Yaşlı adam bastonuna yaslandı.", "Yaşlı", "niteleme", "Adamın niteliğini bildiriyor."),
    ("Geniş yollardan geçtik.", "Geniş", "niteleme", "Yolların niteliğini bildiriyor."),
    ("Taze simit aldım.", "Taze", "niteleme", "Simidin durumunu bildiriyor."),
    ("Karanlık odada korkuyordum.", "Karanlık", "niteleme", "Odanın niteliğini bildiriyor."),
    ("Güzel şarkılar dinledik.", "Güzel", "niteleme", "Şarkıların niteliğini bildiriyor."),
    # belirtme
    ("Bu kitabı daha önce okumuştum.", "Bu", "belirtme", "Kitabı işaret ederek gösteriyor."),
    ("Şu ağacın altında dinlenelim.", "Şu", "belirtme", "Ağacı işaret ederek gösteriyor."),
    ("O çocuk bahçede top oynuyor.", "O", "belirtme", "Çocuğu işaret ederek gösteriyor."),
    ("Bu akşam sinemaya gidelim.", "Bu", "belirtme", "Akşamı işaret ederek gösteriyor."),
    # sayı
    ("Bahçede üç kedi oynuyor.", "üç", "sayi", "Asıl sayı sıfatı."),
    ("İkinci katta oturuyoruz.", "İkinci", "sayi", "Sıra sayı sıfatı."),
    ("Sepete beşer elma koydu.", "beşer", "sayi", "Üleştirme sayı sıfatı."),
    ("Yarım ekmek aldım.", "Yarım", "sayi", "Kesir sayı sıfatı."),
    ("Dört mevsimi de severim.", "Dört", "sayi", "Asıl sayı sıfatı."),
    # belgisiz
    ("Bazı öğrenciler sınıfa geç kaldı.", "Bazı", "belgisiz", "Belirsiz sayı bildiriyor."),
    ("Her sabah erkenden kalkarım.", "Her", "belgisiz", "Tek tek hepsini kapsıyor."),
    ("Hiçbir çaba boşa gitmez.", "Hiçbir", "belgisiz", "Belirsiz olumsuzluk bildiriyor."),
    ("Birkaç dakika bekleyin.", "Birkaç", "belgisiz", "Belirsiz miktar bildiriyor."),
    ("Bütün gün yağmur yağdı.", "Bütün", "belgisiz", "Tamamını kapsıyor."),
    ("Kimi insanlar kahvesiz yapamaz.", "Kimi", "belgisiz", "Belirsiz sayı bildiriyor."),
    # soru
    ("Hangi şehirde yaşıyorsun?", "Hangi", "soru", "Varlığı sorgulayan soru sıfatı."),
    ("Kaç kişi geldi?", "Kaç", "soru", "Sayıyı sorgulayan soru sıfatı."),
    ("Kaçıncı sınıfta okuyorsun?", "Kaçıncı", "soru", "Sırayı sorgulayan soru sıfatı."),
    ("Nasıl kahve içersin?", "Nasıl", "soru", "Niteliği sorgulayan soru sıfatı."),
    ("Hangi renk seni daha çok etkiledi?", "Hangi", "soru", "Varlığı sorgulayan soru sıfatı."),
]

# ----------------------------------------------------------------------
# HTML ŞABLONU
# ----------------------------------------------------------------------
HTML = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sıfat Avcısı</title>
<style>
  :root {
    --bg1: #fff3e0; --bg2: #ffe0d6; --card: rgba(255,255,255,.92); --ink: #2b2433; --muted: #7a7184;
    --accent: #e4572e; --accent2: #f29e4c; --ok: #2a9d6f; --bad: #d64545; --line: rgba(60,40,80,.12);
    --shadow: 0 10px 30px rgba(120,60,40,.15);
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg1: #1d1a2b; --bg2: #2b1d2e; --card: rgba(40,36,58,.92); --ink: #f3eefb; --muted: #aaa2bd;
      --line: rgba(255,255,255,.12); --shadow: 0 10px 30px rgba(0,0,0,.45);
    }
  }
  * { box-sizing: border-box; }
  html, body { min-height: 100%; }
  body {
    margin: 0; color: var(--ink);
    font-family: "Trebuchet MS", "Segoe UI", system-ui, sans-serif;
    background: linear-gradient(135deg, var(--bg1), var(--bg2)) fixed;
    display: flex; justify-content: center; padding: 16px; overflow-x: hidden;
  }
  /* yüzen arka plan harfleri */
  .bubbles { position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }
  .bubbles span {
    position: absolute; bottom: -60px; font-weight: 700; opacity: .10; color: var(--accent);
    animation: yuksel linear infinite;
  }
  @keyframes yuksel { to { transform: translateY(-115vh) rotate(25deg); } }

  main { position: relative; z-index: 1; width: 100%; max-width: 660px; }
  header { text-align: center; margin: 6px 0 14px; }
  h1 { margin: 6px 0 2px; font-size: 2.2rem; letter-spacing: .5px;
       background: linear-gradient(90deg, var(--accent), var(--accent2));
       -webkit-background-clip: text; background-clip: text; color: transparent; }
  .logo { display: inline-block; font-size: 2.2rem; animation: salin 3s ease-in-out infinite; transform-origin: 70% 70%; }
  @keyframes salin { 0%,100% { transform: rotate(-8deg); } 50% { transform: rotate(10deg); } }
  .sub { color: var(--muted); margin: 0 0 6px; }

  .card {
    background: var(--card); border: 1px solid var(--line); box-shadow: var(--shadow);
    border-radius: 20px; padding: 22px; margin-bottom: 14px; backdrop-filter: blur(6px);
    animation: gir .45s cubic-bezier(.2,.8,.2,1);
  }
  @keyframes gir { from { opacity: 0; transform: translateY(18px) scale(.98); } to { opacity: 1; transform: none; } }

  .row { display: flex; gap: 10px; flex-wrap: wrap; }
  button {
    font: inherit; cursor: pointer; border: 2px solid var(--line);
    background: var(--card); color: var(--ink); border-radius: 14px; padding: 11px 16px;
    transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease, background .15s ease;
  }
  button:hover:not(:disabled) { transform: translateY(-2px); box-shadow: 0 6px 14px rgba(0,0,0,.12); border-color: var(--accent); }
  button:active:not(:disabled) { transform: translateY(0) scale(.97); }
  button.primary { background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; border-color: transparent; font-weight: 700; }
  button:disabled { cursor: default; }

  .menu-btn { flex: 1 1 220px; text-align: left; padding: 16px; }
  .menu-btn b { display: block; font-size: 1.1rem; margin-bottom: 4px; }
  .menu-btn small { opacity: .9; font-weight: normal; }

  .topbar { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; font-size: .95rem; color: var(--muted); }
  .progress { height: 10px; background: var(--line); border-radius: 99px; overflow: hidden; margin-bottom: 14px; }
  .progress i { display: block; height: 100%; width: 0; background: linear-gradient(90deg, var(--accent), var(--accent2)); border-radius: 99px; transition: width .5s cubic-bezier(.2,.8,.2,1); }
  .hearts { font-size: 1.15rem; letter-spacing: 2px; }
  .heart-lost { display: inline-block; animation: kalpKay .5s ease; }
  @keyframes kalpKay { 0% { transform: scale(1.8) rotate(-15deg); } 60% { transform: scale(.7); } 100% { transform: scale(1); } }
  .score { font-weight: 700; color: var(--ink); }
  .bump { animation: zipla .4s ease; }
  @keyframes zipla { 40% { transform: scale(1.35); color: var(--accent); } }

  .question { color: var(--muted); font-size: 1rem; margin-bottom: 4px; }
  .sentence { font-size: 1.6rem; line-height: 2.3; margin: 6px 0 14px; }
  .sentence.shake { animation: salla .45s; }
  @keyframes salla { 20%,60% { transform: translateX(-8px); } 40%,80% { transform: translateX(8px); } }

  .word { display: inline-block; padding: 0 8px; margin: 0 1px; border-radius: 12px; border: 2px solid transparent; background: none; font-size: inherit; line-height: 1.7; }
  .word:hover:not(:disabled) { background: rgba(228,87,46,.12); box-shadow: none; }
  .word.ok, button.ok { background: var(--ok); color: #fff; border-color: var(--ok); animation: zipla .5s ease; }
  .word.bad, button.bad { background: var(--bad); color: #fff; border-color: var(--bad); animation: salla .45s; }
  mark { background: linear-gradient(120deg, #ffe08a, #ffd166); color: #2b2433; border-radius: 10px; padding: 2px 10px; animation: isik 1.6s ease-in-out infinite; }
  @keyframes isik { 50% { box-shadow: 0 0 0 6px rgba(255,209,102,.35); } }

  .types { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; }
  .types button { border-left: 8px solid var(--tc, var(--line)); text-align: left; font-weight: 700; }
  .types button small { display: block; font-weight: normal; color: inherit; opacity: .75; font-size: .75rem; margin-top: 2px; }

  .feedback { min-height: 3.2em; margin-top: 12px; padding: 0; border-radius: 12px; }
  .feedback.ok, .feedback.bad { padding: 10px 14px; animation: gir .3s ease; }
  .feedback.ok { background: rgba(42,157,111,.14); color: var(--ok); }
  .feedback.bad { background: rgba(214,69,69,.12); color: var(--bad); }

  .hidden { display: none; }
  .big { font-size: 2.6rem; margin: 6px 0; text-align: center; animation: zipla .8s ease; }
  .final { text-align: center; }
  .stars { font-size: 2rem; margin: 6px 0 10px; }

  .tools { position: fixed; top: 10px; right: 10px; z-index: 5; }
  .tools button { padding: 8px 12px; border-radius: 99px; }

  #konfeti { position: fixed; inset: 0; pointer-events: none; z-index: 9; }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation: none !important; transition: none !important; }
  }
</style>
</head>
<body>
<div class="bubbles" id="bubbles" aria-hidden="true"></div>
<canvas id="konfeti"></canvas>
<div class="tools"><button id="sesBtn" onclick="sesDegis()" title="Sesi aç/kapat" aria-label="Sesi aç/kapat">🔊</button></div>

<main>
  <header>
    <h1><span class="logo">🔎</span> Sıfat Avcısı</h1>
    <p class="sub">Türkçedeki sıfatları bul, türlerini tanı!</p>
  </header>

  <section id="menu" class="card">
    <p><strong>Oyun modunu seç:</strong></p>
    <div class="row">
      <button class="primary menu-btn" onclick="basla('bul')"><b>🎯 Sıfatı bul</b><small>Cümledeki sıfata dokun</small></button>
      <button class="primary menu-btn" onclick="basla('tur')"><b>🧩 Türünü seç</b><small>Sıfatın türünü tahmin et</small></button>
    </div>
    <p class="sub" id="rekor" style="margin-top:14px"></p>
  </section>

  <section id="oyun" class="card hidden">
    <div class="topbar">
      <span id="soruNo"></span>
      <span class="hearts" id="can"></span>
      <span class="score" id="puan"></span>
    </div>
    <div class="progress"><i id="ilerleme"></i></div>
    <div id="soruMetni" class="question"></div>
    <div id="cumle" class="sentence"></div>
    <div id="turler" class="types"></div>
    <div id="geri" class="feedback"></div>
    <div class="row" style="margin-top:12px"><button id="sonraki" class="primary hidden" onclick="sonraki()">Sonraki →</button></div>
  </section>

  <section id="bitis" class="card hidden final">
    <div class="big" id="bitisBaslik"></div>
    <div class="stars" id="yildiz"></div>
    <p id="bitisPuan"></p>
    <div class="row" style="justify-content:center">
      <button class="primary" onclick="basla(mod)">Tekrar oyna</button>
      <button onclick="menuye()">Menü</button>
    </div>
  </section>
</main>

<script>
const CUMLELER = __CUMLELER__;
const TURLER = __TURLER__;
const SORU_SAYISI = 10;
const CAN_SAYISI = 3;

let mod = 'bul', havuz = [], i = 0, puan = 0, seri = 0, can = CAN_SAYISI, cevaplandi = false, dogruSayi = 0;

const $ = id => document.getElementById(id);
const kucuk = s => s.toLocaleLowerCase('tr');
const temizle = w => w.replace(/[.,!?;:"'()]/g, '');
const azHareket = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- SES (Web Audio, dosya gerekmez) ---------- */
let ac = null, sesAcik = true;
try { sesAcik = localStorage.getItem('sifat_ses') !== 'kapali'; } catch (e) {}
function sesHazir() {
  if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { ac = null; } }
  if (ac && ac.state === 'suspended') ac.resume();
  return ac;
}
function nota(frek, baslangic, sure, tip, ses) {
  const a = sesHazir(); if (!a || !sesAcik) return;
  const o = a.createOscillator(), g = a.createGain();
  o.type = tip || 'sine'; o.frequency.value = frek;
  const t = a.currentTime + baslangic;
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(ses || 0.18, t + 0.02);
  g.gain.exponentialRampToValueAtTime(0.0001, t + sure);
  o.connect(g); g.connect(a.destination);
  o.start(t); o.stop(t + sure + 0.05);
}
const SES = {
  tik:    () => nota(520, 0, .06, 'triangle', .08),
  dogru:  () => { nota(659, 0, .12, 'triangle'); nota(988, .1, .22, 'triangle'); },
  yanlis: () => { nota(220, 0, .18, 'sawtooth', .12); nota(165, .14, .28, 'sawtooth', .12); },
  seri:   () => { nota(784, 0, .1, 'square', .08); nota(1047, .09, .1, 'square', .08); nota(1319, .18, .2, 'square', .08); },
  zafer:  () => [523, 659, 784, 1047].forEach((f, k) => nota(f, k * .13, .3, 'triangle')),
  uzgun:  () => [392, 330, 262, 196].forEach((f, k) => nota(f, k * .17, .3, 'sine')),
};
function sesGuncelle() { $('sesBtn').textContent = sesAcik ? '🔊' : '🔇'; }
function sesDegis() {
  sesAcik = !sesAcik;
  try { localStorage.setItem('sifat_ses', sesAcik ? 'acik' : 'kapali'); } catch (e) {}
  sesGuncelle();
  if (sesAcik) SES.tik();
}

/* ---------- KONFETİ ---------- */
const cv = $('konfeti'), cx = cv.getContext('2d');
let parcalar = [], konfetiCalisiyor = false;
function boyutla() { cv.width = innerWidth; cv.height = innerHeight; }
addEventListener('resize', boyutla); boyutla();
function konfeti(adet, x, y) {
  if (azHareket) return;
  const renkler = ['#e4572e', '#f29e4c', '#2a9d8f', '#3d7ea6', '#8e5ea2', '#ffd166'];
  for (let k = 0; k < adet; k++) {
    parcalar.push({
      x: x ?? innerWidth / 2, y: y ?? innerHeight / 3,
      vx: (Math.random() - .5) * 12, vy: Math.random() * -11 - 3,
      r: Math.random() * 6 + 4, a: Math.random() * 6, va: (Math.random() - .5) * .4,
      c: renkler[Math.floor(Math.random() * renkler.length)], omur: 110 + Math.random() * 50,
    });
  }
  if (!konfetiCalisiyor) { konfetiCalisiyor = true; requestAnimationFrame(konfetiCiz); }
}
function konfetiCiz() {
  cx.clearRect(0, 0, cv.width, cv.height);
  parcalar.forEach(p => {
    p.vy += .35; p.x += p.vx; p.y += p.vy; p.a += p.va; p.omur--;
    cx.save(); cx.translate(p.x, p.y); cx.rotate(p.a);
    cx.globalAlpha = Math.max(0, Math.min(1, p.omur / 40));
    cx.fillStyle = p.c; cx.fillRect(-p.r / 2, -p.r / 2, p.r, p.r * .6);
    cx.restore();
  });
  parcalar = parcalar.filter(p => p.omur > 0 && p.y < cv.height + 20);
  if (parcalar.length) requestAnimationFrame(konfetiCiz);
  else { konfetiCalisiyor = false; cx.clearRect(0, 0, cv.width, cv.height); }
}

/* ---------- ARKA PLAN HARFLERİ ---------- */
(function () {
  const harf = 'ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ';
  const kap = $('bubbles');
  if (azHareket) return;
  for (let k = 0; k < 16; k++) {
    const s = document.createElement('span');
    s.textContent = harf[Math.floor(Math.random() * harf.length)];
    s.style.left = Math.random() * 100 + '%';
    s.style.fontSize = (24 + Math.random() * 48) + 'px';
    s.style.animationDuration = (14 + Math.random() * 18) + 's';
    s.style.animationDelay = (-Math.random() * 20) + 's';
    kap.appendChild(s);
  }
})();

/* ---------- OYUN ---------- */
function karistir(a) {
  a = a.slice();
  for (let k = a.length - 1; k > 0; k--) {
    const j = Math.floor(Math.random() * (k + 1));
    [a[k], a[j]] = [a[j], a[k]];
  }
  return a;
}

function rekorOku(m) {
  try { return parseInt(localStorage.getItem('sifat_rekor_' + m) || '0', 10); } catch (e) { return 0; }
}
function rekorYaz(m, v) {
  try { localStorage.setItem('sifat_rekor_' + m, String(v)); } catch (e) {}
}
function menuRekor() {
  $('rekor').textContent = '🏆 Rekorların — Sıfatı bul: ' + rekorOku('bul') + ' | Türünü seç: ' + rekorOku('tur');
}

function ekranGoster(id) {
  ['menu', 'oyun', 'bitis'].forEach(k => $(k).classList.toggle('hidden', k !== id));
}

function basla(m) {
  sesHazir(); SES.tik();
  mod = m;
  havuz = karistir(CUMLELER).slice(0, SORU_SAYISI);
  i = 0; puan = 0; seri = 0; can = CAN_SAYISI; dogruSayi = 0;
  ekranGoster('oyun');
  goster();
}

function menuye() {
  SES.tik();
  ekranGoster('menu');
  menuRekor();
}

function ust(kayipKalp, puanZipla) {
  $('soruNo').textContent = 'Soru ' + (i + 1) + '/' + havuz.length;
  $('can').innerHTML = '❤️'.repeat(can) +
    (kayipKalp ? '<span class="heart-lost">🖤</span>' : '') +
    '🖤'.repeat(Math.max(0, CAN_SAYISI - can - (kayipKalp ? 1 : 0)));
  $('puan').textContent = 'Puan: ' + puan + (seri >= 3 ? '  🔥' + seri : '');
  $('ilerleme').style.width = (i / havuz.length * 100) + '%';
  if (puanZipla) { $('puan').classList.remove('bump'); void $('puan').offsetWidth; $('puan').classList.add('bump'); }
}

function goster() {
  cevaplandi = false;
  const s = havuz[i];
  ust();
  $('geri').textContent = '';
  $('geri').className = 'feedback';
  $('sonraki').classList.add('hidden');
  const kelimeler = s.cumle.split(' ');
  const cumleDiv = $('cumle');
  const turDiv = $('turler');
  cumleDiv.innerHTML = '';
  turDiv.innerHTML = '';
  cumleDiv.classList.remove('shake');

  if (mod === 'bul') {
    $('soruMetni').textContent = '🎯 Cümledeki sıfatı bul:';
    kelimeler.forEach(k => {
      const b = document.createElement('button');
      b.className = 'word';
      b.textContent = k;
      b.onclick = () => cevapBul(b, k);
      cumleDiv.appendChild(b);
    });
  } else {
    $('soruMetni').textContent = '🧩 Vurgulanan sıfat hangi türden?';
    kelimeler.forEach(k => {
      if (kucuk(temizle(k)) === kucuk(s.sifat)) {
        const m = document.createElement('mark');
        m.textContent = k;
        cumleDiv.appendChild(m);
        cumleDiv.appendChild(document.createTextNode(' '));
      } else {
        cumleDiv.appendChild(document.createTextNode(k + ' '));
      }
    });
    Object.keys(TURLER).forEach(key => {
      const b = document.createElement('button');
      b.innerHTML = TURLER[key].ad;
      b.style.setProperty('--tc', TURLER[key].renk);
      b.dataset.tur = key;
      b.onclick = () => cevapTur(b, key);
      turDiv.appendChild(b);
    });
  }
}

function sonucIsle(dogru, buton) {
  const s = havuz[i];
  cevaplandi = true;
  let kayip = false;
  if (dogru) {
    seri++; dogruSayi++;
    puan += 10 + (seri >= 3 ? 5 : 0);
    buton.classList.add('ok');
    $('geri').className = 'feedback ok';
    $('geri').textContent = '✅ Doğru! ' + s.sifat + ' → ' + TURLER[s.tur].ad + ' sıfatı. ' + s.aciklama;
    if (seri >= 3) { SES.seri(); const r = buton.getBoundingClientRect(); konfeti(30, r.left + r.width / 2, r.top); }
    else SES.dogru();
  } else {
    seri = 0; can--; kayip = true;
    buton.classList.add('bad');
    $('cumle').classList.add('shake');
    $('geri').className = 'feedback bad';
    $('geri').textContent = '❌ Yanlış. Doğrusu: ' + s.sifat + ' → ' + TURLER[s.tur].ad + ' sıfatı. ' + s.aciklama;
    SES.yanlis();
    if (navigator.vibrate) navigator.vibrate(120);
  }
  document.querySelectorAll('#cumle button, #turler button').forEach(b => b.disabled = true);
  ust(kayip, dogru);
  $('ilerleme').style.width = ((i + 1) / havuz.length * 100) + '%';
  $('sonraki').classList.remove('hidden');
  $('sonraki').textContent = (can <= 0 || i === havuz.length - 1) ? 'Sonucu gör →' : 'Sonraki →';
}

function cevapBul(btn, kelime) {
  if (cevaplandi) return;
  const dogru = kucuk(temizle(kelime)) === kucuk(havuz[i].sifat);
  sonucIsle(dogru, btn);
  if (!dogru) {
    document.querySelectorAll('#cumle button').forEach(b => {
      if (kucuk(temizle(b.textContent)) === kucuk(havuz[i].sifat)) b.classList.add('ok');
    });
  }
}

function cevapTur(btn, key) {
  if (cevaplandi) return;
  const dogru = key === havuz[i].tur;
  sonucIsle(dogru, btn);
  if (!dogru) {
    document.querySelectorAll('#turler button').forEach(b => {
      if (b.dataset.tur === havuz[i].tur) b.classList.add('ok');
    });
  }
}

function sonraki() {
  SES.tik();
  if (can <= 0 || i === havuz.length - 1) { bitir(); return; }
  i++;
  goster();
}

function bitir() {
  ekranGoster('bitis');
  const rekor = rekorOku(mod);
  let ek = '';
  if (puan > rekor) { rekorYaz(mod, puan); ek = ' 🏆 Yeni rekor!'; }
  const oran = dogruSayi / havuz.length;
  const yildiz = can <= 0 ? 0 : (oran >= .9 ? 3 : (oran >= .6 ? 2 : 1));
  $('yildiz').textContent = '⭐'.repeat(yildiz) + '☆'.repeat(3 - yildiz);
  if (can <= 0) {
    $('bitisBaslik').textContent = '💔 Canların bitti';
    SES.uzgun();
  } else {
    $('bitisBaslik').textContent = oran >= .9 ? '🎉 Harikasın!' : '👏 Tur bitti';
    SES.zafer();
    konfeti(oran >= .9 ? 160 : 80);
  }
  $('bitisPuan').textContent = dogruSayi + '/' + havuz.length + ' doğru · Toplam puan: ' + puan + ek;
}

sesGuncelle();
menuRekor();
</script>
</body>
</html>
"""


def olustur():
    veri = [
        {"cumle": c, "sifat": s, "tur": t, "aciklama": a}
        for (c, s, t, a) in CUMLELER
    ]
    gecerli = set(TURLER)
    for v in veri:
        assert v["tur"] in gecerli, "Geçersiz tür: " + v["tur"]
        assert v["sifat"].lower() in v["cumle"].lower(), "Sıfat cümlede yok: " + v["cumle"]

    icerik = (
        HTML
        .replace("__CUMLELER__", json.dumps(veri, ensure_ascii=False))
        .replace("__TURLER__", json.dumps(TURLER, ensure_ascii=False))
    )

    try:
        klasor = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        klasor = os.getcwd()
    yol = os.path.join(klasor, "index.html")

    with open(yol, "w", encoding="utf-8") as f:
        f.write(icerik)
    print("Oyun oluşturuldu:", yol, "(", len(veri), "cümle )")


if __name__ == "__main__":
    olustur()
