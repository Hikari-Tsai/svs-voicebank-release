'use strict';
{
const REPO = 'https://github.com/Hikari-Tsai/svs-voicebank-release', FILE = REPO + '/blob/main/';
const BANKS = window.VOICEBANKS || [];
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const link = (url, text) => `<a href="${esc(url)}">${esc(text)}</a>`;

/* ---- 文字：中文寫在 index.html，這裡放英文、日文，以及由程式組出的句子 ---- */
const T = {
zh: {play:'播放', stop:'停止', pause:'暫停動畫', resume:'播放動畫', title:'SVS Voicebank Release｜免費歌聲合成聲庫', menu:'網站選單', rollName:'可以點選的鋼琴捲簾', singer:'歌手名稱', phonemizer:'音素器', lang:'演唱語言', range:'建議音域', version:'版本',
  by:a=>`聲音提供：${a}`, go:'前往下載頁', soon:'製作中，尚未提供下載', agree:'下載前，請先在 Release 頁面閱讀並同意規約。', limit:'本聲庫另外規定：', terms:'個別規約', more:'詳細介紹',
  chart:'錄音資料的音高分佈', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'點長條可以聽音高', art:(b,o)=>`「${b}」立繪的著作權屬於${o}。© ${o}`, none:'尚未公布', site:'官方網頁', none2:'目前還沒有聲庫。',
  license:'LICENSE', common:'聲庫使用規約', guide:'安裝教學', third:'第三方元件授權（中文）', releases:'所有版本'},
en: {play:'Play', stop:'Stop', pause:'Pause animations', resume:'Play animations', title:'SVS Voicebank Release | Free singing voicebanks', menu:'Site menu', rollName:'Piano roll you can edit', singer:'Singer name', phonemizer:'Phonemizer', lang:'Sings in', range:'Recommended range', version:'Version',
  by:a=>`Voice provided by ${a}`, go:'Go to the download page', soon:'In production, not available yet', agree:'Please read and agree to the terms on the Release page before downloading.', limit:'Additional rule for this voicebank: ', terms:'Voicebank-specific terms', more:'Details (in Chinese)',
  chart:'Recorded data by pitch', tip:(n,s)=>`${n}: ${s} s`, tipNone:'Select a bar to hear the pitch', art:(b,o)=>`Copyright in the illustration of "${b}" belongs to ${o}. © ${o}`, none:'To be announced', site:'Official website', none2:'There are no voicebanks yet.',
  license:'LICENSE', common:'Terms of Use', guide:'Installation guide', third:'Third-party licenses (in Chinese)', releases:'All releases',
  skip:'Skip to main content', navWhat:'What it is', navBanks:'Voicebanks', navHow:'How to use', navRules:'Rules', navContact:'Contact',
  h1:'Write a melody and let a voicebank sing it', lead:'Singing voicebanks made with the authorization of real artists. Free for personal, non-commercial use. No application needed.',
  ctaBanks:'See the voicebanks', notOpen:'Free, but not open source', shuffle:'New melody', clear:'Clear', rollHint:'Select a cell to add or remove a note. This is a simple demo tone, not the sound of a voicebank.',
  offH:'Every voice here is officially authorized', off1:'Every voicebank is formally commissioned by the artist or their management, with written authorization. None of them are fan works. The voices and related rights belong to the artists and rights holders.',
  off2:'To keep the artist and the voicebank apart, each voicebank has its own character. In VTuber culture this is usually a variant or recolored version of the artist\'s design, so viewers can tell them apart at a glance.',
  whatH:'A voicebank is an instrument that sings', whatP:'It does not write songs, and it does not decide how to sing them. Every pitch, every word and every breath is arranged by the composer, just as a piano plays what is on the score.',
  s1h:'A singer records many performances', s1p:'The recordings are cut into short pieces and organized into a voicebank.', s2h:'A composer writes the melody and lyrics', s2p:'Notes are placed in the music software, then the pitch is shaped by hand.',
  s3h:'The voicebank sings it', s3p:'A neural network turns noise into the spectrum of a singing voice, step by step, and then into sound. It remains an instrument and does not replace the creator.',
  banksH:'Choose a voice', howH:'Start creating in three steps', h1h:'Read the terms', h1p:'Read the Terms of Use and the voicebank-specific terms.',
  h2h:'Download from the Release page', h2p:'By downloading, you confirm that you have read and agree to the LICENSE, the Terms of Use and the voicebank-specific terms. If you do not agree, do not download.',
  h3h:'Drag it into OpenUtau', h3p:'Drag the zip file into the OpenUtau window without unzipping it, choose the singer and phonemizer, and start writing.',
  rulesH:'The voice belongs to the artist. Please respect it.', doH:'Please do', do1:'Agree to the terms before using a voicebank, and download it only from the official source.', do2:'Credit the voicebank when you publish, and say that the vocals are synthesized and not sung by the artist.',
  dontH:'Please do not', no1:'Pass on, share or sell the voicebank files.', no2:'Impersonate the artist in speech, singing or endorsements.', no3:'Make political, religious, adult, hateful or fraudulent content, or anything that may harm the artist\'s reputation.', no4:'Use the voicebank, its synthesized vocals or the character illustrations for AI training.',
  askH:'Ask for permission first', askP:'Commercial releases, advertising and other commercial use, and any use by companies or organizations. Platform revenue from videos or live streams needs no application where the voicebank-specific terms allow it.',
  fan:'Fan art is welcome. Newly created, non-profit works based on a voicebank character that are published for free need no application. Some voicebanks have additional limits, so check the voicebank-specific terms.',
  contactH:'For licensing and reports, contact the artist\'s team', contactP:'For commercial licensing, use by companies or organizations, and reports of unauthorized distribution or infringement, contact the artist\'s management team or company.',
  foot:'This page is a summary. If it differs from the terms, the Traditional Chinese version of the terms prevails. This is not an open source project. All rights reserved.'},
ja: {play:'再生', stop:'停止', pause:'アニメーションを停止', resume:'アニメーションを再生', title:'SVS Voicebank Release｜無料の歌声合成ライブラリ', menu:'サイトメニュー', rollName:'編集できるピアノロール', singer:'シンガー名', phonemizer:'音素器', lang:'歌唱言語', range:'推奨音域', version:'バージョン',
  by:a=>`音声提供：${a}`, go:'ダウンロードページへ', soon:'制作中（未公開）', agree:'ダウンロードの前に、Release ページで規約を読み、同意してください。', limit:'このライブラリの追加規定：', terms:'個別規約', more:'詳しい紹介（中国語）',
  chart:'収録データの音高分布', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'バーを押すと音高を確認できます', art:(b,o)=>`「${b}」の立ち絵の著作権は${o}に帰属します。© ${o}`, none:'未公表', site:'公式サイト', none2:'ライブラリはまだありません。',
  license:'LICENSE', common:'利用規約', guide:'インストール方法', third:'第三者コンポーネントのライセンス（中国語）', releases:'すべてのバージョン',
  skip:'本文へ移動', navWhat:'ライブラリとは', navBanks:'ライブラリ一覧', navHow:'使い方', navRules:'利用ルール', navContact:'連絡窓口',
  h1:'メロディーを書けば、歌ってくれる', lead:'実在のアーティストの許諾を得て制作された、歌声合成ライブラリを公開しています。個人の非商用利用は無料で、申請は不要です。',
  ctaBanks:'ライブラリを見る', notOpen:'無料ですが、オープンソースではありません', shuffle:'別のメロディー', clear:'消去', rollHint:'マスを押すと音符を追加・削除できます。再生されるのは見本の音で、ライブラリの歌声ではありません。',
  offH:'すべての声に、正式な許諾があります', off1:'すべてのライブラリは、アーティスト本人または所属事務所の正式な委託により、書面による許諾を得て制作されています。同人作品や二次創作ではありません。声と関連する権利は、アーティストと権利者に帰属します。',
  off2:'アーティスト本人とライブラリを区別するため、各ライブラリには専用のキャラクターがいます。VTuber の文化では、本人のデザインの差分や色違いであることが多く、ひと目で見分けられます。',
  whatH:'ライブラリは、歌う楽器です', whatP:'自分で曲を書くことも、歌い方を決めることもありません。音の高さも、言葉も、息継ぎも、すべて作り手が組み立てます。ピアノが楽譜どおりに鳴るのと同じです。',
  s1h:'歌い手がたくさんの歌を録音する', s1p:'録音を短く切り分け、ライブラリとして整理します。', s2h:'作り手がメロディーと歌詞を書く', s2p:'音楽ソフトで音符を並べ、音高の動きを整えます。',
  s3h:'ライブラリがそのとおりに歌う', s3p:'ニューラルネットワークがノイズから少しずつ歌声のスペクトルを作り、音に変えます。役割はあくまで楽器で、作り手の代わりにはなりません。',
  banksH:'声を選ぶ', howH:'3ステップではじめる', h1h:'まず規約を読む', h1p:'利用規約と、各ライブラリの個別規約をお読みください。',
  h2h:'Release ページからダウンロード', h2p:'ダウンロードした時点で、LICENSE、利用規約、個別規約を読み、同意したものとみなします。同意しない場合はダウンロードしないでください。',
  h3h:'OpenUtau にドラッグする', h3p:'zip は解凍せずに OpenUtau のウィンドウへドラッグし、シンガーと音素器を選べば、すぐに作り始められます。',
  rulesH:'声はアーティストのものです', doH:'必ず守ってください', do1:'規約に同意したうえで利用し、公式の配布元からダウンロードしてください。', do2:'作品を公開する際はクレジットを表記し、合成音声であり、アーティスト本人の歌唱ではないことを明示してください。',
  dontH:'しないでください', no1:'ライブラリのファイルを転送、共有、販売すること。', no2:'アーティスト本人になりすまして発言、歌唱、宣伝をすること。', no3:'政治、宗教、成人向け、ヘイト、詐欺に関する内容や、アーティストの名誉を損なうおそれのある内容を作ること。', no4:'ライブラリ、合成した歌声、キャラクターの立ち絵を AI 学習に使うこと。',
  askH:'事前に同意が必要な用途', askP:'商業リリースや広告などの商用利用、および法人・団体による利用。動画・配信のプラットフォーム収益は、個別規約が認める場合は申請不要です。',
  fan:'ファンアートを歓迎します。ライブラリのキャラクターを題材に新しく創作し、非営利かつ無料で公開する場合、申請は不要です。追加の制限があるライブラリもあるため、個別規約をご確認ください。',
  contactH:'許諾や通報は、アーティストの窓口へ', contactP:'商用ライセンス、法人・団体による利用、無断配布や権利侵害の通報は、アーティストのマネジメントチームまたは所属企業までお願いします。',
  foot:'このページは要約です。規約と相違がある場合は、繁体字中国語版の規約が優先します。本プロジェクトはオープンソースではなく、すべての権利を留保します。'}};
const L = $$('[data-t]'); for (const e of L) T.zh[e.dataset.t] = e.textContent;
const store = {get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} }};
const asked = new URLSearchParams(location.search).get('lang') || store.get('lang') || navigator.language || 'zh';
let lang = /^ja/i.test(asked) ? 'ja' : /^zh/i.test(asked) ? 'zh' : 'en', t = T[lang];
const ext = {zh: '', en: '.en', ja: '.ja'};
const docs = () => ({license: FILE + (lang === 'zh' ? 'LICENSE' : `LICENSE${ext[lang]}.txt`), common: `${FILE}TERMS_OF_USE${ext[lang]}.md`, guide: `${FILE}docs/install-guide${ext[lang]}.md`, third: FILE + 'THIRD_PARTY_LICENSES.md', releases: REPO + '/releases'});

/* ---- 聲音：只用來示意音高 ---- */
let audio;
function tone(midi, len = .35, at = 0) {
  audio ??= new (window.AudioContext || window.webkitAudioContext)();
  audio.resume();
  const s = audio.currentTime + at, o = audio.createOscillator(), f = audio.createBiquadFilter(), g = audio.createGain(), v = audio.createOscillator(), d = audio.createGain();
  o.type = 'sawtooth'; o.frequency.value = 440 * 2 ** ((midi - 69) / 12); f.type = 'bandpass'; f.frequency.value = 900; f.Q.value = .8;
  v.frequency.value = 5.5; d.gain.setValueAtTime(0, s); d.gain.linearRampToValueAtTime(5, s + .25); v.connect(d).connect(o.detune);
  g.gain.setValueAtTime(0, s); g.gain.linearRampToValueAtTime(.16, s + .03); g.gain.setValueAtTime(.16, s + Math.max(.04, len - .07)); g.gain.linearRampToValueAtTime(0, s + len);
  o.connect(f).connect(g).connect(audio.destination); o.start(s); v.start(s); o.stop(s + len + .05); v.stop(s + len + .05);
}
const NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'], noteName = m => NAMES[m % 12] + (Math.floor(m / 12) - 1);

/* ---- 首頁的鋼琴捲簾 ---- */
const SCALE = [76, 74, 72, 69, 67, 64, 62, 60], KANA = [...'うたをきかせてららら'], svg = $('#roll');
let notes = [[0,6,2],[2,4,2],[4,2,3],[7,3,1],[8,1,3],[11,3,2],[13,4,2]], cols = 16, playing = false, head = 0, last = 0, lit = -1;
let still = store.get('still') ? store.get('still') === '1' : matchMedia('(prefers-reduced-motion:reduce)').matches;
function drawRoll() {
  const w = svg.clientWidth || 900, h = svg.clientHeight || 280, cw = w / cols, rh = h / SCALE.length;
  svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  let s = '';
  for (let r = 0; r < SCALE.length; r++) s += `<rect x="0" y="${r*rh}" width="${w}" height="${rh}" fill="${r % 2 ? '#30275f' : '#372d6b'}"/>`;
  for (let c = 1; c < cols; c++) s += `<path d="M${c*cw} 0V${h}" stroke="#463b80" stroke-width="${c % 4 ? 1 : 3}"/>`;
  const sorted = [...notes].sort((a, b) => a[0] - b[0]);
  sorted.forEach(([c, r, n], i) => { const x = c*cw + 2, y = r*rh + 3, on = head >= c && head < c + n;
    s += `<g><rect class="nt" x="${x}" y="${y}" width="${n*cw - 4}" height="${rh - 6}" rx="8" fill="${on ? '#ffd43b' : '#ffb8d2'}"/>${n*cw < 40 ? '' : `<text x="${x + 9}" y="${y + rh/2 + 3}" font-size="${Math.min(18, rh*.55)}" font-weight="700" fill="#1d1738" lang="ja">${KANA[i % KANA.length]}</text>`}</g>`; });
  let p = '';
  sorted.forEach(([c, r, n]) => { const y = r*rh + rh/2, a = n*cw < 72 ? (c + n/2)*cw : c*cw + 38; p += `${p ? `S${c*cw - 4} ${y} ` : 'M'}${a} ${y}L${Math.max(a, (c + n)*cw - 16)} ${y}`; });
  s += `<path d="${p}" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".9" pointer-events="none"/><g id="head" pointer-events="none"><path d="M0 0V${h}" stroke="#9fd4ff" stroke-width="3"/><path d="M-9 0H9L0 13z" fill="#9fd4ff"/></g>`;
  svg.innerHTML = s; moveHead();
}
const moveHead = () => $('#head')?.setAttribute('transform', `translate(${head / cols * svg.clientWidth} 0)`);
function tick(now) {
  const dt = Math.min(.1, (now - last) / 1000); last = now;
  if (playing || (!still && !document.hidden && scrollY < innerHeight)) {
    head += dt * (playing ? 5 : 2.4); if (head >= cols) head = 0;
    const i = notes.findIndex(([c, , n]) => head >= c && head < c + n);
    if (i !== lit) { lit = i; if (playing && i >= 0) tone(SCALE[notes[i][1]], notes[i][2] / 5); drawRoll(); } else moveHead();
  }
  requestAnimationFrame(tick);
}
svg.addEventListener('click', e => {
  const b = svg.getBoundingClientRect(), c = Math.floor((e.clientX - b.left) / b.width * cols), r = Math.floor((e.clientY - b.top) / b.height * SCALE.length);
  const hit = notes.findIndex(n => n[1] === r && c >= n[0] && c < n[0] + n[2]);
  if (hit >= 0) notes.splice(hit, 1);
  else { notes = notes.filter(n => c < n[0] || c >= n[0] + n[2] || (n[2] = c - n[0]) > 0); notes.push([c, r, 1]); if (!playing) tone(SCALE[r]); }
  lit = -1; drawRoll();
});
const setPlay = v => { playing = v; if (v) { head = 0; lit = -1; } $('#play').textContent = v ? t.stop : t.play; };
$('#play').onclick = () => setPlay(!playing);
$('#clear').onclick = () => { notes = []; drawRoll(); };
$('#shuffle').onclick = () => { notes = []; let c = 0, r = 3 + Math.floor(Math.random() * 3);
  while (c < cols) { const n = Math.min(cols - c, 1 + Math.floor(Math.random() * 3)); notes.push([c, r, n]); c += n; r = Math.max(0, Math.min(7, r + Math.floor(Math.random() * 5) - 2)); }
  lit = -1; drawRoll(); };

/* ---- 聲庫：資料來自 voicebanks.js，由發佈程式產生 ---- */
const fit = b => `object-fit:${b.image.width > b.image.height ? 'cover' : 'contain'}`;
const rays = i => `<svg class="rays" viewBox="0 0 400 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="200" cy="250" r="190" fill="#30275f"/><circle cx="200" cy="250" r="128" fill="#463b80"/>${[...Array(16)].map((_, k) => { const x = (k*97 + i*53) % 400, y = (k*151 + i*31) % 560, r = 4 + k % 4*3; return `<path fill="${k % 3 ? '#ffb8d2' : '#ffd43b'}" d="M${x} ${y - r}l${r*.3} ${r*.7} ${r*.7} ${r*.3} ${-r*.7} ${r*.3} ${-r*.3} ${r*.7} ${-r*.3} ${-r*.7} ${-r*.7} ${-r*.3} ${r*.7} ${-r*.3}z"/>`; }).join('')}</svg>`;
function chart(b) {
  if (!b.pitch.length) return '';
  const max = Math.max(...b.pitch.map(p => p[1])), [lo, hi] = b.range_midi || [0, 0];
  return `<div class="range"><p><span>${esc(t.chart)}</span><output>${esc(t.tipNone)}</output></p><div class="bars">${b.pitch.map(([m, s]) => `<button type="button" tabindex="-1" class="${m >= lo && m <= hi ? 'in' : ''}" data-m="${+m}" data-s="${+s}" aria-label="${esc(t.tip(noteName(m), Math.round(s)))}"><i style="height:${(s / max * 100).toFixed(1)}%"></i></button>`).join('')}</div><div class="ticks"><span>${noteName(b.pitch[0][0])}</span><span>${noteName(b.pitch[b.pitch.length - 1][0])}</span></div></div>`;
}
function drawBanks() {
  $('#bankList').innerHTML = BANKS.map((b, i) => {
    const open = b.status === 'public', limit = b.restrictions?.[lang];
    const stage = b.image ? `<img class="art" loading="lazy" src="${esc(b.image.src)}" alt="${esc(b.name)}" style="${fit(b)}"><small>${esc(t.art(b.name, b.image.owner))}</small>`
      : `<div class="soon"><div class="eq" aria-hidden="true">${[...Array(9)].map((_, k) => `<i style="animation-delay:${-(k*.37 % 1.5).toFixed(2)}s"></i>`).join('')}</div>${esc(t.soon)}</div>`;
    const facts = [[t.lang, b.language[lang]], [t.range, b.range], [t.singer, b.singer], [t.phonemizer, b.phonemizer], [t.version, `${b.version}（${b.framework}）`]];
    return `<article class="bank" id="${esc(b.id.replace('/', '-'))}"><div class="stage">${rays(i)}${stage}</div><div class="info"><h3>${esc(b.name)}</h3><p class="by">${esc(t.by(b.artist))}</p>
      <dl class="facts">${facts.filter(f => f[1]).map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>${chart(b)}
      <p class="go">${open ? `<a class="btn" href="${esc(b.release_url)}">${esc(t.go)}</a>` : `<span class="btn off">${esc(t.soon)}</span>`}${link(b.terms[lang], t.terms)}${link(b.page, t.more)}</p>
      ${open ? `<p class="note">${esc(t.agree)}</p>` : ''}${limit ? `<p class="note"><b>${esc(t.limit)}</b>${esc(limit)}</p>` : ''}</div></article>`;
  }).join('') || `<p>${esc(t.none2)}</p>`;
  const star = BANKS.find(b => b.image), box = $('#heroChar');
  box.hidden = !star;
  if (star) box.innerHTML = `<img src="${esc(star.image.src)}" alt="${esc(star.name)}" style="${fit(star)}"><figcaption>${esc(star.name)}　© ${esc(star.image.owner)}</figcaption>`;
  const seen = new Set();
  $('#contacts').innerHTML = BANKS.filter(b => !seen.has(b.artist) && seen.add(b.artist)).map(b => {
    const mail = /^[^\s@]+@[^\s@]+$/.test(b.contact || ''), web = /^https?:/.test(b.website || '');
    return `<li><b>${esc(b.artist)}</b>${b.contact ? (mail ? link('mailto:' + b.contact, b.contact) : /^https?:/.test(b.contact) ? link(b.contact, b.contact) : `<span>${esc(b.contact)}</span>`) : `<span>${esc(t.none)}</span>`}${web ? link(b.website, t.site) : ''}</li>`; }).join('');
}
$('#bankList').addEventListener('click', e => { const b = e.target.closest('.bars button'); if (b) { show(b); tone(+b.dataset.m); } });
$('#bankList').addEventListener('pointerover', e => { const b = e.target.closest('.bars button'); if (b) show(b); });
function show(b) { const r = b.closest('.range'); r.querySelector('.hit')?.classList.remove('hit'); b.classList.add('hit'); r.querySelector('output').textContent = t.tip(noteName(+b.dataset.m), Math.round(b.dataset.s)); }

/* ---- 動畫與語言 ---- */
function drawGifs() {
  for (const g of $$('.gif')) g.innerHTML = `<img src="gif/${g.dataset.gif}.${still ? 'png' : 'gif'}" width="480" height="320" loading="lazy" alt="">`;
  document.documentElement.classList.toggle('still', still);
  $('#motion').textContent = still ? t.resume : t.pause;
}
$('#motion').onclick = () => { still = !still; store.set('still', still ? '1' : '0'); drawGifs(); };
function setLang(l) {
  lang = l; t = T[l]; document.documentElement.lang = {zh: 'zh-Hant', en: 'en', ja: 'ja'}[l];
  for (const e of L) e.textContent = t[e.dataset.t] ?? T.zh[e.dataset.t];
  for (const b of $$('[data-lang]')) b.setAttribute('aria-pressed', b.dataset.lang === l);
  document.title = t.title; $('.top nav').setAttribute('aria-label', t.menu); svg.setAttribute('aria-label', t.rollName);
  const d = docs(), row = (...k) => k.map(x => link(d[x], t[x])).join('');
  $('#license').href = d.license; $('#termsLinks').innerHTML = row('common', 'license'); $('#installLinks').innerHTML = row('guide'); $('#footLinks').innerHTML = row('license', 'common', 'guide', 'third', 'releases');
  $('#play').textContent = playing ? t.stop : t.play; $('#motion').textContent = still ? t.resume : t.pause;
  drawBanks();
}
for (const b of $$('[data-lang]')) b.onclick = () => { store.set('lang', b.dataset.lang); setLang(b.dataset.lang); };
setLang(lang); drawGifs(); drawRoll();
new ResizeObserver(drawRoll).observe(svg); requestAnimationFrame(n => { last = n; tick(n); });
const spy = new IntersectionObserver(es => { for (const e of es) $(`.top nav a[href="#${e.target.id}"]`)?.classList.toggle('on', e.isIntersecting); }, {rootMargin: '-45% 0px -50%'});
for (const s of $$('section[id]')) spy.observe(s);
}
