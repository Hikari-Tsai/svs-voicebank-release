'use strict';
{
const REPO = 'https://github.com/Hikari-Tsai/svs-voicebank-release', FILE = REPO + '/blob/main/';
const BANKS = window.VOICEBANKS || [];
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const link = (url, text) => `<a href="${esc(url)}">${esc(text)}</a>`;

/* ---- 文字：中文寫在 index.html，這裡放英文、日文，以及由程式組出的句子 ---- */
const T = {
zh: {pause:'暫停動畫', resume:'播放動畫', title:'虛擬歌手聲庫計畫｜SVS Voicebank Release', menu:'網站選單', livePlay:'播放作曲直播片段', stars:n=>`在 GitHub 給我星星，目前 ${n} 顆`, pick:'選擇要和 OpenUtau 比較的軟體', item:'項目', cmpNote:d=>`資料整理於 ${d}，價格與功能以各家官方網站為準。各產品名稱與標誌屬於各自的權利人。`, singer:'歌手名稱', phonemizer:'音素器', lang:'演唱語言', range:'建議音域', version:'版本',
  by:a=>`聲音提供：${a}`, go:'前往下載頁', soon:'製作中，尚未提供下載', agree:'下載前，請先在 Release 頁面閱讀並同意規約。', limit:'本聲庫另外規定：', terms:'個別規約', more:'詳細介紹',
  chart:'錄音資料的音高分佈', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'點長條可以看錄音秒數', art:(b,o)=>`「${b}」立繪的著作權屬於${o}。© ${o}`, none:'尚未公布', site:'官方網頁', none2:'目前還沒有聲庫。',
  license:'LICENSE', common:'聲庫使用規約', guide:'安裝教學', third:'第三方元件授權（中文）', releases:'所有版本'},
en: {pause:'Pause animations', resume:'Play animations', title:'Virtual Singer Voicebank Project | SVS Voicebank Release', menu:'Site menu', livePlay:'Play the songwriting stream clip', star:'Star', stars:n=>`Star on GitHub, current stars: ${n}`, pick:'Choose software to compare with OpenUtau', item:'Item', cmpNote:d=>`As of ${d}. See each official website for current prices and features. Product names and logos belong to their respective owners.`, singer:'Singer name', phonemizer:'Phonemizer', lang:'Sings in', range:'Recommended range', version:'Version',
  by:a=>`Voice provided by ${a}`, go:'Go to the download page', soon:'In production, not available yet', agree:'Please read and agree to the terms on the Release page before downloading.', limit:'Additional rule for this voicebank: ', terms:'Voicebank-specific terms', more:'Details (in Chinese)',
  chart:'Recorded data by pitch', tip:(n,s)=>`${n}: ${s} s`, tipNone:'Select a bar to see the recorded time', art:(b,o)=>`Copyright in the illustration of "${b}" belongs to ${o}. © ${o}`, none:'To be announced', site:'Official website', none2:'There are no voicebanks yet.',
  license:'LICENSE', common:'Terms of Use', guide:'Installation guide', third:'Third-party licenses (in Chinese)', releases:'All releases',
  skip:'Skip to main content', navWhat:'What it is', navBanks:'Voicebanks', navHow:'How to use', navRules:'Rules', navContact:'Contact',
  h1:'Virtual Singer Voicebank Project', lead:'Free for personal, non-commercial use. No application needed.',
  ctaBanks:'See the voicebanks', getOu:'Download OpenUtau', licenseCta:'License notice', commonCta:'Common Terms',
  offH:'Every voice comes from a real person', off1:'A virtual artist gives a person a second form of existence. A voicebank gives that form a singing voice that can be composed. It carries the tone and breath of a real person and becomes the virtual persona\'s extension into music. Even when the artist is away from the studio, the voice can still step into the next melody.',
  off2:'For the composer, singing is no longer only the result of a single recording. It is abstracted into pitch, expression and time, to be weighed, rewritten and rearranged like words on a page. A real person leaves the essence of the voice, the creator gives it a new context, and the work is born between the two.',
  whatH:'A voicebank is an instrument that sings', whatP:'It does not write songs, and it does not decide how to sing them. Every pitch, every word and every breath is arranged by the composer, just as a piano plays what is on the score.',
  navAbout:'About', aiP:'The AI here means machine learning driven by neural networks. It is not a large language model (LLM), and it does not write lyrics or music for you.',
  liveH:'See a voicebank used in real songwriting', liveP:'A clip from one of Hikari\'s songwriting streams (in Chinese), starting at 1:21:22. See what writing a song with a voicebank actually looks like.', liveNote:'The voicebank shown is Xia Yu Yao for Synthesizer V, which is not part of this project.', liveOpen:'Watch on YouTube',
  ouH:'What is OpenUtau?', ouP:'OpenUtau is a free singing synthesis editor for Windows, macOS and Linux. Enter notes and lyrics, and the voicebank sings them. It carries on the UTAU community and its voicebanks, and also supports AI voicebanks such as DiffSinger. The voicebanks here are made for OpenUtau.',
  whyP:'Voicebanks for commercial software are made in partnership with the vendor, so it is hard for an individual to have their own. OpenUtau and DiffSinger are free, and anyone can train and release a voicebank. That is also why this project can be offered for free.',
  cmpH:'Singing synthesis software compared', g1h:'Sample concatenation + DSP', g1p:'Pre-recorded syllables are joined together, then signal processing adjusts pitch and length. It is stable, but can sound more mechanical.',
  g2h:'Neural network', g2p:'The model learns how to sing directly from many recordings, so note transitions and breaths sound more natural. The DiffSinger voicebanks here belong to this type, and their quality depends largely on the singing the artist provides.',
  trainH:'How do I train a singing voice?', t1h:'Explore DiffSinger yourself', t1p:'Study the free DiffSinger repository and train on your own graphics card. To make a voicebank for OpenUtau, see the version maintained by the OpenVPI community.', t1a:'Original DiffSinger', t1b:'OpenVPI version',
  t2h:'Use Hikari\'s automated pipeline', t2p:'DiffSinger AutoPipe is an end-to-end program packaged by Hikari. It automates everything from cleaning recordings and training models to producing the voicebank and an analysis report. You still need your own NVIDIA graphics card.', t2a:'Go to diffsinger-autopipe',
  t3h:'Have Hikari train it for you', t3p:'Some computing power is still available, roughly equal to 14 RTX 5090 graphics cards, and training requests are being accepted. There is no fee, but places are limited.', t3n:'Limited places. Applications may close at any time.',
  t3c:'Before submitting the form, check every related term one by one. Make sure that you accept them all and are able to see the collaboration through.', t3r:'Basic requirements include being 18 or older, providing at least 2 hours of dry vocals, and agreeing to release the finished voicebank for free.', t3a:'See the terms and form (in Chinese)',
  aboutH:'I\'m Hikari', ab1:'I am a music creator and mixing engineer, and work as a software engineer at a music company. I have trained voicebanks for several artists with over a million followers, and for many independent VTubers.',
  ab2:'Much of the training framework, tools and code behind this comes from the generous work of other engineers. Sharing the finished voicebanks for free is a way to carry that spirit on.', abLink:'My background and music',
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
  foot1:'All voicebanks are formally commissioned by the artists or their management and are not fan works. Please respect intellectual property rights and follow the terms of use.', foot2:'This page is a summary. If it differs from the terms, the Traditional Chinese version of the terms prevails.', foot3:'This is a free project. Voicebanks can be downloaded free of charge, but their use is subject to the terms, and the original commissioning teams reserve all rights.'},
ja: {pause:'アニメーションを停止', resume:'アニメーションを再生', title:'バーチャルシンガー歌声ライブラリ計画｜SVS Voicebank Release', menu:'サイトメニュー', livePlay:'作曲配信のクリップを再生', star:'スター', stars:n=>`GitHub でスターを付ける、現在のスター数 ${n}`, pick:'OpenUtau と比較するソフトを選ぶ', item:'項目', cmpNote:d=>`${d}時点の情報です。最新の価格と機能は各公式サイトをご確認ください。製品名とロゴは各権利者に帰属します。`, singer:'シンガー名', phonemizer:'音素器', lang:'歌唱言語', range:'推奨音域', version:'バージョン',
  by:a=>`音声提供：${a}`, go:'ダウンロードページへ', soon:'制作中（未公開）', agree:'ダウンロードの前に、Release ページで規約を読み、同意してください。', limit:'このライブラリの追加規定：', terms:'個別規約', more:'詳しい紹介（中国語）',
  chart:'収録データの音高分布', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'バーを押すと収録秒数を表示します', art:(b,o)=>`「${b}」の立ち絵の著作権は${o}に帰属します。© ${o}`, none:'未公表', site:'公式サイト', none2:'ライブラリはまだありません。',
  license:'LICENSE', common:'利用規約', guide:'インストール方法', third:'第三者コンポーネントのライセンス（中国語）', releases:'すべてのバージョン',
  skip:'本文へ移動', navWhat:'ライブラリとは', navBanks:'ライブラリ一覧', navHow:'使い方', navRules:'利用ルール', navContact:'連絡窓口',
  h1:'バーチャルシンガー歌声ライブラリ計画', lead:'個人の非商用利用は無料、申請不要',
  ctaBanks:'ライブラリを見る', getOu:'OpenUtau をダウンロード', licenseCta:'ライセンス告知', commonCta:'共通規約',
  offH:'すべての声は、実在の人から生まれる', off1:'バーチャルアーティストは、一人の人間に第二の存在のかたちを与えます。歌声ライブラリは、そのかたちに、作曲できる歌声を与えます。実在の人の音色と息づかいを受け継ぎ、バーチャルな姿を音楽の中へと広げていく。アーティストがスタジオにいないときも、声は次の旋律へ歩み出せます。',
  off2:'作曲者にとって、歌声はもはや一度の録音の結果だけではありません。音の高さ、表情、時間へと抽象化され、言葉のように練り、書き換え、組み直すことができます。人が声の本質を残し、作り手が新しい文脈を与える。作品は、その二つの間に生まれます。',
  whatH:'ライブラリは、歌う楽器です', whatP:'自分で曲を書くことも、歌い方を決めることもありません。音の高さも、言葉も、息継ぎも、すべて作り手が組み立てます。ピアノが楽譜どおりに鳴るのと同じです。',
  navAbout:'発起人', aiP:'ここでいう AI は、ニューラルネットワークによる機械学習のことです。大規模言語モデル（LLM）ではなく、人の代わりに作詞や作曲をすることもありません。',
  liveH:'ライブラリで作曲する様子を見る', liveP:'Hikari の作曲配信（中国語）の一場面を、1:21:22 から再生します。歌声ライブラリを使った曲作りの実際の様子をご覧ください。', liveNote:'配信で使っているのは Synthesizer V の「夏語遙」で、本プロジェクトのライブラリではありません。', liveOpen:'YouTube で見る',
  ouH:'OpenUtau とは？', ouP:'OpenUtau は、Windows、macOS、Linux で使える無料の歌声合成エディターです。音符と歌詞を入力すると、ライブラリがそのとおりに歌います。UTAU のコミュニティとライブラリを受け継ぎ、DiffSinger などの AI ライブラリにも対応しています。ここで公開しているライブラリは、OpenUtau で使います。',
  whyP:'商用ソフトのライブラリは企業との協力がなければ作れず、個人が自分のライブラリを持つのは簡単ではありません。OpenUtau と DiffSinger は無料で使えるので、誰でもライブラリを学習し、公開できます。このプロジェクトを無料で続けられる理由でもあります。',
  cmpH:'歌声合成ソフトの比較', g1h:'波形接続 + DSP', g1p:'あらかじめ録音した音節をつなぎ、信号処理で音高と長さを調整します。安定している一方、機械的に聞こえやすい方式です。',
  g2h:'ニューラルネットワーク', g2p:'大量の歌声から歌い方を直接学習するため、音のつながりや息づかいがより自然です。ここで公開している DiffSinger ライブラリもこの方式で、品質はアーティストが提供する歌声に大きく左右されます。',
  trainH:'歌声を学習させるには？', t1h:'DiffSinger を自分で研究する', t1p:'無料で使える DiffSinger のリポジトリを調べ、自分のグラフィックボードで学習します。OpenUtau 用のライブラリを作る場合は、OpenVPI コミュニティが管理する版が参考になります。', t1a:'DiffSinger オリジナル版', t1b:'OpenVPI 版',
  t2h:'Hikari の自動化プログラムを使う', t2p:'DiffSinger AutoPipe は、Hikari がまとめ直したエンドツーエンドのプログラムです。録音の整理から学習、ライブラリと分析レポートの出力まで自動で行えます。こちらも自分の NVIDIA グラフィックボードが必要です。', t2a:'diffsinger-autopipe へ',
  t3h:'Hikari に学習を依頼する', t3p:'RTX 5090 約14枚分に相当する計算資源にまだ余裕があり、学習の依頼を受け付けています。費用はかかりませんが、人数に限りがあります。', t3n:'数量限定です。予告なく締め切る場合があります。',
  t3c:'フォームを送信する前に、関連するすべての条項を一つずつ確認してください。内容に同意でき、最後まで協力できると判断した場合のみお申し込みください。', t3r:'18歳以上であること、2時間以上のドライボーカルを提供すること、完成したライブラリの無料公開に同意することなどが基本条件です。', t3a:'条項と申込フォームを見る（中国語）',
  aboutH:'Hikari です', ab1:'クリエイター、ミックスエンジニアとして活動し、本業は音楽会社のソフトウェアエンジニアです。フォロワー100万人を超える複数のアーティストのほか、多くの個人勢のライブラリも学習してきました。',
  ab2:'学習の仕組みやツール、プログラムの多くは、ほかのエンジニアの惜しみない貢献に支えられています。完成したライブラリを無料で公開することも、この文化を受け継ぐ取り組みの一つです。', abLink:'経歴と音楽作品',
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
  foot1:'すべてのライブラリは、アーティスト本人または所属事務所の正式な委託により制作されたもので、同人作品ではありません。知的財産権を尊重し、利用規約をお守りください。', foot2:'このページは要約です。規約と相違がある場合は、繁体字中国語版の規約が優先します。', foot3:'本プロジェクトは無料プロジェクトです。無料でダウンロードできますが、利用には規約が適用され、すべての権利は委託元のチームが留保します。'}};
const L = $$('[data-t]'); for (const e of L) T.zh[e.dataset.t] = e.textContent;
const store = {get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} }};
const asked = new URLSearchParams(location.search).get('lang') || store.get('lang') || navigator.language || 'zh';
let lang = /^ja/i.test(asked) ? 'ja' : /^zh/i.test(asked) ? 'zh' : 'en', t = T[lang];
const ext = {zh: '', en: '.en', ja: '.ja'};
const docs = () => ({license: FILE + (lang === 'zh' ? 'LICENSE' : `LICENSE${ext[lang]}.txt`), common: `${FILE}TERMS_OF_USE${ext[lang]}.md`, guide: `${FILE}docs/install-guide${ext[lang]}.md`, third: FILE + 'THIRD_PARTY_LICENSES.md', releases: REPO + '/releases'});

const NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'], noteName = m => NAMES[m % 12] + (Math.floor(m / 12) - 1);

/* ---- 首頁的鋼琴捲簾：只有畫面，沒有聲音 ---- */
const ROWS = 8, KANA = [...'うたをきかせてららら'], svg = $('#roll');
let notes = [[0,6,2],[2,4,2],[4,2,3],[7,3,1],[8,1,3],[11,3,2],[13,4,2]], cols = 16, head = 0, last = 0, lit = -1;
let still = store.get('still') ? store.get('still') === '1' : matchMedia('(prefers-reduced-motion:reduce)').matches;
function drawRoll() {
  const w = svg.clientWidth || 900, h = svg.clientHeight || 280, cw = w / cols, rh = h / ROWS;
  svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  let s = '';
  for (let r = 0; r < ROWS; r++) s += `<rect x="0" y="${r*rh}" width="${w}" height="${rh}" fill="${r % 2 ? '#30275f' : '#372d6b'}"/>`;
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
  if (!still && !document.hidden && scrollY < innerHeight) {
    head += dt * 2.4; if (head >= cols) head = 0;
    const i = notes.findIndex(([c, , n]) => head >= c && head < c + n);
    if (i !== lit) { lit = i; drawRoll(); } else moveHead();
  }
  requestAnimationFrame(tick);
}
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
  const seen = new Set();
  $('#contacts').innerHTML = BANKS.filter(b => !seen.has(b.artist) && seen.add(b.artist)).map(b => {
    const mail = /^[^\s@]+@[^\s@]+$/.test(b.contact || ''), web = /^https?:/.test(b.website || '');
    return `<li><b>${esc(b.artist)}</b>${b.contact ? (mail ? link('mailto:' + b.contact, b.contact) : /^https?:/.test(b.contact) ? link(b.contact, b.contact) : `<span>${esc(b.contact)}</span>`) : `<span>${esc(t.none)}</span>`}${web ? link(b.website, t.site) : ''}</li>`; }).join('');
}
$('#bankList').addEventListener('click', e => { const b = e.target.closest('.bars button'); if (b) show(b); });
$('#bankList').addEventListener('pointerover', e => { const b = e.target.closest('.bars button'); if (b) show(b); });
function show(b) { const r = b.closest('.range'); r.querySelector('.hit')?.classList.remove('hit'); b.classList.add('hit'); r.querySelector('output').textContent = t.tip(noteName(+b.dataset.m), Math.round(b.dataset.s)); }

/* ---- GitHub 星星數：開啟網頁時向 GitHub API 取得；從 GitHub 回來時再更新一次 ---- */
let stars = null, starred = false;
function drawStars() {
  if (stars === null) return;            // 還沒取得數字時，只顯示按鈕
  const n = stars.toLocaleString('en-US');
  for (const a of $$('.star')) { const b = a.querySelector('.stars'); b.textContent = n; b.hidden = false; a.setAttribute('aria-label', t.stars(n)); }
}
async function loadStars() {
  try {
    const r = await fetch('https://api.github.com/repos/' + REPO.split('/').slice(-2).join('/'), {cache: 'no-cache', headers: {Accept: 'application/vnd.github+json'}});
    const n = r.ok ? (await r.json()).stargazers_count : null;
    if (Number.isInteger(n)) { stars = n; store.set('stars', n); }
  } catch {}                              // 連不上或超過每小時次數時，沿用上次的數字
  if (stars === null && /^\d+$/.test(store.get('stars') ?? '')) stars = +store.get('stars');
  drawStars();
}
for (const a of $$('.star')) a.addEventListener('click', () => { starred = true; });
const back = () => { if (starred && !document.hidden) { starred = false; loadStars(); } };
document.addEventListener('visibilitychange', back); addEventListener('pageshow', back);

/* ---- 直播片段：按下播放才載入 YouTube ---- */
$('#play').onclick = () => {
  const f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/NlSZfMXcgNQ?start=4882&autoplay=1&rel=0'; f.title = t.livePlay;
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
  $('#screen').replaceChildren(f); f.focus();
};

/* ---- 軟體比較：資料在 engines.js。窄螢幕只顯示 OpenUtau 和選到的那一個 ---- */
let pick = 1;
function drawCompare() {
  const {products: P, rows, checked} = window.ENGINES, cls = i => i === 0 ? 'own' : i === pick ? '' : 'away';
  const cell = s => { const [a, ...more] = s.split('|'); return `${more.length ? `<b>${esc(a)}</b>` : esc(a)}${more.map(m => `<small>${esc(m)}</small>`).join('')}`; };
  $('#cmp').innerHTML = `<thead><tr><th scope="col" aria-label="${esc(t.item)}"></th>${P.map((p, i) => `<th scope="col" class="${cls(i)}"><a href="${esc(p.url)}"><img${p.dark ? ' class="dark"' : ''} src="${esc(p.logo)}" alt="" width="44" height="44"><span>${esc(p.name)}</span></a></th>`).join('')}</tr></thead><tbody>${rows[lang].map(([h, ...c]) => `<tr><th scope="row">${esc(h)}</th>${c.map((x, i) => `<td class="${cls(i)}">${cell(x)}</td>`).join('')}</tr>`).join('')}</tbody>`;
  $('#pick').setAttribute('aria-label', t.pick);
  $('#pick').innerHTML = P.slice(1).map((p, i) => `<button type="button" data-i="${i + 1}" aria-pressed="${i + 1 === pick}">${esc(p.name)}</button>`).join('');
  $('#cmpNote').textContent = t.cmpNote(checked[lang]);
}
$('#pick').onclick = e => { const b = e.target.closest('button'); if (b) { pick = +b.dataset.i; drawCompare(); $(`#pick [data-i="${pick}"]`).focus(); } };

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
  document.title = t.title; $('.top nav').setAttribute('aria-label', t.menu);
  const d = docs(), row = (...k) => k.map(x => link(d[x], t[x])).join('');
  $('#license').href = d.license; $('#common').href = d.common; $('#termsLinks').innerHTML = row('common', 'license'); $('#installLinks').innerHTML = row('guide'); $('#footLinks').innerHTML = row('license', 'common', 'guide', 'third', 'releases');
  $('#motion').textContent = still ? t.resume : t.pause;
  $('#play')?.setAttribute('aria-label', t.livePlay); const live = $('#screen iframe'); if (live) live.title = t.livePlay;
  drawBanks(); drawCompare(); drawStars();
}
for (const b of $$('[data-lang]')) b.onclick = () => { store.set('lang', b.dataset.lang); setLang(b.dataset.lang); };
setLang(lang); drawGifs(); drawRoll(); loadStars();
new ResizeObserver(drawRoll).observe(svg); requestAnimationFrame(n => { last = n; tick(n); });
const spy = new IntersectionObserver(es => { for (const e of es) $(`.top nav a[href="#${e.target.id}"]`)?.classList.toggle('on', e.isIntersecting); }, {rootMargin: '-45% 0px -50%'});
for (const s of $$('section[id]')) spy.observe(s);
}
