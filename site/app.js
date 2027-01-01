'use strict';
{
const REPO = 'https://github.com/Hikari-Tsai/svs-voicebank-release', FILE = REPO + '/blob/main/';
const BANKS = window.VOICEBANKS || [];
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const link = (url, text) => `<a href="${esc(url)}">${esc(text)}</a>`;

/* ---- 文字：中文寫在 index.html，這裡放英文、日文，以及由程式組出的句子 ---- */
const T = {
zh: {uses:{non_commercial:['非商業作品','個人投稿、同好分享'], platform_revenue:['平台收益','廣告分潤、贊助'], commercial_release:['商業發行','串流上架、CD、下載販售']}, usesH:'可以怎麼用', demoPlay:n=>`試聽：${n}`, demoStop:n=>`暫停：${n}`, demoSeek:'播放位置', demoBy:'試聽這個聲庫', demoFail:'無法播放，請稍後再試', usesMore:'詳見個別規約', specH:'技術規格', helpFor:k=>`說明：${k}`, may:{yes:'可以', ask:'需取得授權', no:'不可以', null:'未定'},
  loA:'最低音', hiA:'最高音', semis:n=>`${n} 個半音`, fitOk:'原調就能唱', fitShift:n=>`${n > 0 ? '升' : '降'} ${Math.abs(n)} 個半音就能唱`, fitWide:n=>`比建議音域寬 ${n} 個半音，建議調整旋律`, apply:'套用移調', fitSoon:'製作中', copy:'複製來源標示', copied:'已複製', creditFor:'選擇聲庫', usesA:'選擇使用情境', ans:{ok:'可以', ask:'請先取得同意', no:'不可以', bank:'看個別規約'}, basis:'依據：', readTerms:'閱讀共通條款', toContact:'查看聯絡窗口', toBanks:'選擇聲庫，查看個別規約',
  pause:'暫停動畫', resume:'播放動畫', title:'虛擬歌手聲庫計畫｜SVS Voicebank Release', menu:'網站選單', livePlay:'播放作曲直播片段', stars:n=>`在 GitHub 給我星星，目前 ${n} 顆`, pick:'選擇要和 OpenUtau 比較的軟體', item:'項目', cmpNote:d=>`資料整理於 ${d}，價格與功能以各家官方網站為準。各產品名稱與標誌屬於各自的權利人。`, singer:'歌手名稱', phonemizer:'音素器', lang:'演唱語言', range:'建議音域', version:'版本', released:'發佈日期',
  by:a=>`聲音提供：${a}`, go:'前往下載頁', soon:'製作中，尚未提供下載', agree:'下載前，請先在 Release 頁面閱讀並同意規約。', limit:'本聲庫另外規定：', terms:'個別規約', more:'詳細介紹',
  chart:'錄音資料的音高分佈', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'點長條可以看錄音秒數', art:(b,o)=>`「${b}」立繪的著作權屬於${o}。© ${o}`, none:'尚未公布', site:'官方網頁', none2:'目前還沒有聲庫。',
  license:'LICENSE', common:'聲庫使用規約', guide:'安裝教學', third:'第三方元件授權（中文）', releases:'所有版本'},
en: {uses:{non_commercial:['Non-commercial works','personal posts, sharing with fellow fans'], platform_revenue:['Platform revenue','ad revenue, viewer support'], commercial_release:['Commercial release','streaming, CDs, paid downloads']}, usesH:'What you can do', demoPlay:n=>`Listen: ${n}`, demoStop:n=>`Pause: ${n}`, demoSeek:'Playback position', demoBy:'Listen to this voicebank', demoFail:'Could not play. Please try again later', usesMore:'See the voicebank-specific terms', specH:'Technical specifications', helpFor:k=>`About: ${k}`, may:{yes:'Allowed', ask:'Permission required', no:'Not allowed', null:'Undecided'},
  loA:'Lowest note', hiA:'Highest note', semis:n=>`${n} semitone${n === 1 ? '' : 's'}`, fitOk:'Fits in the original key', fitShift:n=>`Fits if moved ${n > 0 ? 'up' : 'down'} ${Math.abs(n)} semitone${Math.abs(n) === 1 ? '' : 's'}`, fitWide:n=>`${n} semitone${n === 1 ? '' : 's'} wider than the recommended range; consider adjusting the melody`, apply:'Transpose', fitSoon:'In production', copy:'Copy the credit', copied:'Copied', creditFor:'Choose a voicebank', usesA:'Choose a use', ans:{ok:'Yes', ask:'Ask for consent first', no:'No', bank:'Check the specific terms'}, basis:'Based on: ', readTerms:'Read the Common Terms', toContact:'See the contacts', toBanks:'Choose a voicebank to see its terms',
  fitH:'Who can sing your song?', fitP:'Drag the two dots to set the lowest and highest notes of your song, and see whether each voicebank can reach them or needs a different key.', fitSong:'Your song', fitNote:'Estimated from each voicebank\'s recommended range. Notes slightly outside it can usually be sung, but the tone may be less stable.',
  creditL:'Example credit to paste into your description', useH:'Can I use it for this?', useP:'Choose a situation to see what the terms say.',
  pause:'Pause animations', resume:'Play animations', title:'Virtual Singer Voicebank Project | SVS Voicebank Release', menu:'Site menu', livePlay:'Play the songwriting stream clip', star:'Star', stars:n=>`Star on GitHub, current stars: ${n}`, pick:'Choose software to compare with OpenUtau', item:'Item', cmpNote:d=>`As of ${d}. See each official website for current prices and features. Product names and logos belong to their respective owners.`, singer:'Singer name', phonemizer:'Phonemizer', lang:'Sings in', range:'Recommended range', version:'Version', released:'Release date',
  by:a=>`Voice provided by ${a}`, go:'Go to the download page', soon:'In production, not available yet', agree:'Please read and agree to the terms on the Release page before downloading.', limit:'Additional rule for this voicebank: ', terms:'Voicebank-specific terms', more:'Details (in Chinese)',
  chart:'Recorded data by pitch', tip:(n,s)=>`${n}: ${s} s`, tipNone:'Select a bar to see the recorded time', art:(b,o)=>`Copyright in the illustration of "${b}" belongs to ${o}. © ${o}`, none:'To be announced', site:'Official website', none2:'There are no voicebanks yet.',
  license:'LICENSE', common:'Terms of Use', guide:'Installation guide', third:'Third-party licenses (in Chinese)', releases:'All releases',
  skip:'Skip to main content', navWhat:'What it is', navBanks:'Voicebanks', navHow:'How to use', navRules:'Rules', navContact:'Contact',
  h1:'Virtual Singer Voicebank Project', lead1:'Some want to leave an everlasting singing voice in the online world. Some want to create together with everyone. Some have damaged vocal cords and hope to ease the strain of their work. Some want to keep their bond with everyone after they graduate. And some want to promote farm produce.',
  lead2:'Whatever the reason, this voicebank project permanently preserves a part of each voice, and looks forward to writing new songs with more creators.',
  lead3:'Free for non-commercial use, and creators are warmly invited to use them.',
  ctaBanks:'See the voicebanks', getOu:'Download OpenUtau', licenseCta:'License notice', commonCta:'Common Terms',
  offH:'Every voice comes from a real person', offBy:'Photo courtesy of ', off1:'A voicebank is like a VTuber: a character performed by a real person. Each one is unique. It goes beyond the limits of time and place, giving creators an easier way to create and artists a different way to take part.',
  whatH:'What is a voicebank?', whatP:'A voicebank is an instrument that sings. It does not write songs, and it does not decide how to sing them. Every pitch, every word and every breath is arranged by the composer, just as a piano plays what is on the score.',
  navAbout:'About', aiP:'The AI here means machine learning driven by neural networks. It is not a large language model (LLM), and it does not write lyrics or music for you.',
  liveH:'See a voicebank used in real songwriting', liveP:'A clip from one of Hikari\'s songwriting streams (in Chinese), starting at 1:21:22. See what writing a song with a voicebank actually looks like.', liveNote:'The voicebank shown is Xia Yu Yao for Synthesizer V, which is not part of this project.', liveOpen:'Watch on YouTube',
  ouH:'What is OpenUtau?', ouP:'OpenUtau is a free singing synthesis editor for Windows, macOS and Linux. Enter notes and lyrics, and the voicebank sings them. It carries on the UTAU community and its voicebanks, and also supports AI voicebanks such as DiffSinger. The voicebanks here are made for OpenUtau.',
  whyP:'Voicebanks for commercial software are made in partnership with the vendor, so it is hard for an individual to have their own. OpenUtau and DiffSinger are free, and anyone can train and release a voicebank. That is also why this project can be offered for free.',
  cmpH:'Singing synthesis software compared', g1h:'Sample concatenation + DSP', g1p:'Pre-recorded syllables are joined together, then signal processing adjusts pitch and length. It is stable, but can sound more mechanical.',
  g2h:'Neural network', g2p:'The model learns how to sing directly from many recordings, so note transitions and breaths sound more natural. The DiffSinger voicebanks here belong to this type, and their quality depends largely on the singing the artist provides.',
  dsH:'What is DiffSinger?', dsP1:'DiffSinger is an open-source singing synthesis technology, and it is at the core of every voicebank here. OpenUtau is the editor where you place notes and lyrics; DiffSinger turns that score into singing. Both run on your own computer, so your work never has to be uploaded to the cloud.', dsP2:'The "Diff" in the name stands for diffusion: the model starts from noise and refines it step by step into the spectrum of a singing voice. Most voicebanks today are made with the version maintained by the community team OpenVPI. It raised the sample rate from 24 kHz to 44.1 kHz and added models that predict pitch, breathiness and other details, so users can adjust them.', dsK1:'First published', dsV1:'May 2021, accepted by AAAI 2022', dsK2:'Authors', dsV2:'Jinglin Liu and four co-authors, Zhejiang University', dsK3:'Maintained by', dsV3:'The OpenVPI community', dsK4:'License', dsV4:'MIT (original), Apache-2.0 (OpenVPI version)', dsPaper:'Read the paper', dsRepo:'OpenVPI version', dsGuide:'Tutorials and resources (Chinese)', dsMH:'Three models inside one voicebank', dsMP:'When you press play, the score passes through these three models in order.', ds1h:'Singing style model: Decides how to sing', ds1p:'In Chinese and Japanese, each syllable can be roughly split into a consonant and a vowel. This model decides how long each one lasts and how early the consonant starts. The vowel usually lands on the beat, so the consonant has to move ahead of it, like the yellow parts before the dashed beat lines in the diagram.', ds1q:'Every singer also has their own habits: how they connect different syllables and notes, how they slide, and how they use vibrato. Fixed algorithms struggle to work this out, so a convolutional or attention neural network learns it instead. The technical name is the variance model.', ds2h:'Acoustic model: Decides the tone', ds2p:'Takes the singing style from the previous step, adds the tone of the voicebank and renders it as a mel spectrogram. This step usually uses a diffusion model working in spectrogram space (or a shallow space).', ds2q:'At this point there is only a spectrogram, not yet sound that people can hear.', ds3h:'Vocoder: Turns it into sound', ds3p:'Turns the spectrum into a waveform you can hear. It is included in the voicebank, so there is nothing extra to install.', ds3q:'We currently use a general-purpose version trained by the community and released by OpenVPI. Once the recordings across all our voicebanks add up to 80 hours, we will train a vocoder of our own.', ds3n:'Current version: ', ds3l:'License: ', dsAh:'What you can adjust', dsAp:'In OpenUtau you can draw the pitch curve yourself, or let the voicebank generate it and then edit it. The voicebanks here also offer gender (GENC) and velocity (VELC) curves, which make the voice thicker or thinner and the articulation quicker or slower. Parameters such as breathiness and tension only exist if they were included in training, and the current voicebanks do not have them.', dsBh:'Good to know before you start', dsBp:'A voicebank has only learned the range and singing style the artist recorded, so the tone becomes unstable far outside them. Rendering takes computing power. A graphics card makes it much faster, but it also works without one, just more slowly.', dsCh:'Only voices given with consent', dsCp:'Because anyone can train a model, the OpenVPI documentation explicitly prohibits using it to generate the voice of anyone without their consent. Every voicebank here was officially commissioned by the artist or their agency.',
  trainH:'How do I train a singing voice?', t1h:'Explore DiffSinger yourself', t1p:'Study the free DiffSinger repository and train on your own graphics card. To make a voicebank for OpenUtau, see the version maintained by the OpenVPI community.', t1a:'Original DiffSinger', t1b:'OpenVPI version',
  t2h:'Use Hikari\'s automated pipeline', t2p:'DiffSinger AutoPipe is an end-to-end program packaged by Hikari. It automates everything from cleaning recordings and training models to producing the voicebank and an analysis report. You still need your own NVIDIA graphics card.', t2a:'Go to diffsinger-autopipe',
  t3h:'Have Hikari train it for you', t3p:'Some computing power is still available, roughly equal to 14 RTX 5090 graphics cards, and training requests are being accepted. There is no fee, but places are limited.', t3n:'Limited places. Applications may close at any time.',
  t3c:'Before submitting the form, check every related term one by one. Make sure that you accept them all and are able to see the collaboration through.', t3r:'Basic requirements include being 18 or older, providing at least 2 hours of dry vocals, and agreeing to release the finished voicebank for free.', t3a:'See the terms and form (in Chinese)',
  aboutH:'I\'m Hikari', ab1:'I am a music creator and mixing engineer, and work as a software engineer at a music company. I have trained voicebanks for several artists with over a million followers, and for many independent VTubers.',
  ab2:'Much of the training framework, tools and code behind this comes from the generous work of other engineers. Sharing the finished voicebanks for free is a way to carry that spirit on.', abLink:'My background and music',
  s1h:'Data: A singer records many performances', s1p:'Recordings of a real singer go through standard mastering and post-production, then are segmented and cataloged at the phoneme level.', s2h:'Training: The voicebank learns to sing like the singer', s2p:'Training uses attention or convolution, so the voicebank learns the singer’s voice and way of singing by itself.', s3h:'Editing: A composer writes the melody and lyrics', s3p:'They arrange the notes in OpenUtau, then fine-tune the details and dynamics of the singing (known as tuning).',
  s4h:'Rendering: The voicebank sings it', s4p:'A neural network removes noise step by step to work out the spectrum of the singing voice, and a vocoder then turns that spectrum into sound. The melody shown is the one you arranged at the top of the page. It remains an instrument and does not replace the creator.',
  banksH:'Choose a voice', howH:'Start creating in three steps', h1h:'Read the terms', h1p:'Read the Terms of Use and the voicebank-specific terms.',
  h2h:'Download from the Release page', h2p:'By downloading, you confirm that you have read and agree to the LICENSE, the Terms of Use and the voicebank-specific terms. If you do not agree, do not download.',
  h3h:'Drag it into OpenUtau', h3p:'Drag the zip file into the OpenUtau window without unzipping it, choose the singer and phonemizer, and start writing.',
  rulesH:'The voice belongs to the artist. Please respect it.', doH:'Please do', do1:'Agree to the terms before using a voicebank, and download it only from the official source.', do2:'Credit the voicebank when you publish, and say that the vocals are synthesized and not sung by the artist.',
  dontH:'Please do not', no1:'Pass on, share or sell the voicebank files.', no2:'Impersonate the artist in speech, singing or endorsements.', no3:'Make political, religious, adult, hateful or fraudulent content, or anything that may harm the artist\'s reputation.', no4:'Use the voicebank, its synthesized vocals or the character illustrations for AI training.',
  askH:'Ask for permission first', askP:'Commercial releases, advertising and other commercial use, and any use by companies or organizations. Platform revenue from videos or live streams needs no application where the voicebank-specific terms allow it.',
  fan:'Fan art is welcome. Newly created, non-profit works based on a voicebank character that are published for free need no application. Some voicebanks have additional limits, so check the voicebank-specific terms.',
  contactH:'For licensing and reports, contact the artist\'s team', contactP:'For commercial licensing, use by companies or organizations, and reports of unauthorized distribution or infringement, contact the artist\'s management team or company.',
  foot1:'All voicebanks are formally commissioned by the artists or their management and are not fan works. Please respect intellectual property rights and follow the terms of use.', foot2:'This page is a summary. If it differs from the terms, the Traditional Chinese version of the terms prevails.', foot3:'This is a free project. Voicebanks can be downloaded free of charge, but their use is subject to the terms, and the original commissioning teams reserve all rights.'},
ja: {uses:{non_commercial:['非商用作品','個人投稿、同好間での共有'], platform_revenue:['プラットフォーム収益','広告収入、投げ銭など'], commercial_release:['商業リリース','ストリーミング配信、CD、ダウンロード販売']}, usesH:'できること', demoPlay:n=>`試聴：${n}`, demoStop:n=>`一時停止：${n}`, demoSeek:'再生位置', demoBy:'このライブラリを試聴', demoFail:'再生できませんでした。しばらくしてからお試しください', usesMore:'詳しくは個別規約へ', specH:'技術仕様', helpFor:k=>`説明：${k}`, may:{yes:'可', ask:'事前の許諾が必要', no:'不可', null:'未定'},
  loA:'最低音', hiA:'最高音', semis:n=>`${n} 半音`, fitOk:'原曲キーで歌えます', fitShift:n=>`${Math.abs(n)} 半音${n > 0 ? '上げる' : '下げる'}と歌えます`, fitWide:n=>`推奨音域より ${n} 半音広いため、メロディーの調整をおすすめします`, apply:'移調する', fitSoon:'制作中', copy:'クレジットをコピー', copied:'コピーしました', creditFor:'ライブラリを選ぶ', usesA:'使い方を選ぶ', ans:{ok:'できます', ask:'事前に同意が必要です', no:'できません', bank:'個別規約を確認'}, basis:'根拠：', readTerms:'共通規約を読む', toContact:'連絡窓口を見る', toBanks:'ライブラリを選んで個別規約を見る',
  fitH:'あなたの曲は誰が歌える？', fitP:'2つの丸を動かして曲の最低音と最高音を決めると、各ライブラリで歌えるか、移調が必要かがわかります。', fitSong:'あなたの曲', fitNote:'各ライブラリの推奨音域をもとにした目安です。少し外れた音も歌えることが多いですが、声が不安定になる場合があります。',
  creditL:'クレジットの例。作品の説明欄に貼り付けられます', useH:'この使い方はできる？', useP:'使い方を選ぶと、規約での扱いを確認できます。',
  pause:'アニメーションを停止', resume:'アニメーションを再生', title:'バーチャルシンガー歌声ライブラリ計画｜SVS Voicebank Release', menu:'サイトメニュー', livePlay:'作曲配信のクリップを再生', star:'スター', stars:n=>`GitHub でスターを付ける、現在のスター数 ${n}`, pick:'OpenUtau と比較するソフトを選ぶ', item:'項目', cmpNote:d=>`${d}時点の情報です。最新の価格と機能は各公式サイトをご確認ください。製品名とロゴは各権利者に帰属します。`, singer:'シンガー名', phonemizer:'音素器', lang:'歌唱言語', range:'推奨音域', version:'バージョン', released:'公開日',
  by:a=>`音声提供：${a}`, go:'ダウンロードページへ', soon:'制作中（未公開）', agree:'ダウンロードの前に、Release ページで規約を読み、同意してください。', limit:'このライブラリの追加規定：', terms:'個別規約', more:'詳しい紹介（中国語）',
  chart:'収録データの音高分布', tip:(n,s)=>`${n}：${s} 秒`, tipNone:'バーを押すと収録秒数を表示します', art:(b,o)=>`「${b}」の立ち絵の著作権は${o}に帰属します。© ${o}`, none:'未公表', site:'公式サイト', none2:'ライブラリはまだありません。',
  license:'LICENSE', common:'利用規約', guide:'インストール方法', third:'第三者コンポーネントのライセンス（中国語）', releases:'すべてのバージョン',
  skip:'本文へ移動', navWhat:'ライブラリとは', navBanks:'ライブラリ一覧', navHow:'使い方', navRules:'利用ルール', navContact:'連絡窓口',
  h1:'バーチャルシンガー\u200b歌声ライブラリ計画', lead1:'ネットの世界に永遠の歌声を残したい人。みんなと一緒に創作したい人。声帯を痛め、仕事の負担を少しでも軽くしたい人。卒業したあとも、みんなとのつながりを残したい人。そして、農産物を売り込みたい人もいます。',
  lead2:'理由が何であっても、この歌声ライブラリ計画は声の一部を永久に保存し、より多くのクリエイターと新しい楽曲を紡いでいけることを楽しみにしています。',
  lead3:'非商用利用は無料です。クリエイターの皆さん、ぜひたくさん使ってください。',
  ctaBanks:'ライブラリを見る', getOu:'OpenUtau をダウンロード', licenseCta:'ライセンス告知', commonCta:'共通規約',
  offH:'すべての声は、実在の人から生まれる', offBy:'写真提供：', off1:'歌声ライブラリは VTuber と同じように、実在の人が演じる一つのキャラクターです。どのライブラリも唯一無二の存在であり、時間や場所の制約を超えて、クリエイターはより手軽に創作でき、アーティストはこれまでとは違う形で創作に参加できます。',
  whatH:'ライブラリとは？', whatP:'ライブラリは、歌う楽器です。自分で曲を書くことも、歌い方を決めることもありません。音の高さも、言葉も、息継ぎも、すべて作り手が組み立てます。ピアノが楽譜どおりに鳴るのと同じです。',
  navAbout:'発起人', aiP:'ここでいう AI は、ニューラルネットワークによる機械学習のことです。大規模言語モデル（LLM）ではなく、人の代わりに作詞や作曲をすることもありません。',
  liveH:'ライブラリで作曲する様子を見る', liveP:'Hikari の作曲配信（中国語）の一場面を、1:21:22 から再生します。歌声ライブラリを使った曲作りの実際の様子をご覧ください。', liveNote:'配信で使っているのは Synthesizer V の「夏語遙」で、本プロジェクトのライブラリではありません。', liveOpen:'YouTube で見る',
  ouH:'OpenUtau とは？', ouP:'OpenUtau は、Windows、macOS、Linux で使える無料の歌声合成エディターです。音符と歌詞を入力すると、ライブラリがそのとおりに歌います。UTAU のコミュニティとライブラリを受け継ぎ、DiffSinger などの AI ライブラリにも対応しています。ここで公開しているライブラリは、OpenUtau で使います。',
  whyP:'商用ソフトのライブラリは企業との協力がなければ作れず、個人が自分のライブラリを持つのは簡単ではありません。OpenUtau と DiffSinger は無料で使えるので、誰でもライブラリを学習し、公開できます。このプロジェクトを無料で続けられる理由でもあります。',
  cmpH:'歌声合成ソフトの比較', g1h:'波形接続 + DSP', g1p:'あらかじめ録音した音節をつなぎ、信号処理で音高と長さを調整します。安定している一方、機械的に聞こえやすい方式です。',
  g2h:'ニューラルネットワーク', g2p:'大量の歌声から歌い方を直接学習するため、音のつながりや息づかいがより自然です。ここで公開している DiffSinger ライブラリもこの方式で、品質はアーティストが提供する歌声に大きく左右されます。',
  dsH:'DiffSinger とは？', dsP1:'DiffSinger はオープンソースの歌声合成技術で、ここで公開しているすべてのライブラリの中核です。OpenUtau は音符と歌詞を入力するエディター、DiffSinger は楽譜を歌声に変える役割を担います。どちらも自分のパソコンで動くので、作品をクラウドにアップロードする必要はありません。', dsP2:'名前の「Diff」は拡散モデル（diffusion）を指します。ノイズから始めて、少しずつ歌声のスペクトルに仕上げていく仕組みです。現在ライブラリ制作で広く使われているのは、コミュニティチーム OpenVPI が保守しているバージョンです。サンプリングレートを 24 kHz から 44.1 kHz に引き上げ、音高や息の成分などを予測するモデルも加わり、ユーザーが調整できるようになりました。', dsK1:'最初の発表', dsV1:'2021年5月（AAAI 2022 に採択）', dsK2:'著者', dsV2:'Jinglin Liu ほか4名（浙江大学）', dsK3:'現在の保守', dsV3:'OpenVPI コミュニティ', dsK4:'ライセンス', dsV4:'MIT（オリジナル版）、Apache-2.0（OpenVPI 版）', dsPaper:'論文を読む', dsRepo:'OpenVPI 版', dsGuide:'チュートリアルと資料の案内（中国語）', dsMH:'一つのライブラリに三つのモデル', dsMP:'再生ボタンを押すと、楽譜はこの三つのモデルを順番に通ります。', ds1h:'歌い方モデル｜どう歌うかを決める', ds1p:'中国語や日本語の一つひとつの音は、おおまかに子音と母音に分けられます。歌い方モデルは、それぞれの長さと、子音をどれだけ前にずらすかを決めます。母音はふつう拍に合わせるので、図の点線（拍）の手前にある黄色い部分のように、子音は前に出ます。', ds1q:'歌手にはそれぞれの癖もあります。異なる音や音符のつなぎ方、しゃくり方、ビブラートのかけ方などです。決まったアルゴリズムでは判断しにくいため、畳み込みやアテンションのニューラルネットワークに学習させます。英語では Variance model と呼ばれます。', ds2h:'音響モデル｜音色を決める', ds2p:'前の段階で得た歌い方に、ライブラリの音色を重ねてメルスペクトログラムを描き出します。ここではふつう拡散モデルを使い、スペクトル空間（または浅い層の空間）で処理します。', ds2q:'この段階ではまだスペクトログラムができただけで、人の耳に聞こえる音にはなっていません。英語では Acoustic model と呼ばれます。', ds3h:'ボコーダー｜音に変える', ds3p:'スペクトルを実際に聞こえる波形に変えます。ライブラリに含まれているので、別途インストールは不要です。', ds3q:'現在は、コミュニティが学習させ、OpenVPI が公開している汎用版を使っています。すべてのライブラリの録音が合計 80 時間に達したら、私たち専用のボコーダーを学習させます。', ds3n:'現在のバージョン：', ds3l:'ライセンス：', dsAh:'調整できること', dsAp:'OpenUtau では、音高の曲線を自分で描くことも、ライブラリに自動生成させてから修正することもできます。ここのライブラリではさらに、ジェンダー（GENC）とベロシティ（VELC）の曲線で、声の太さや発音の速さを変えられます。息の成分や張りなどのパラメーターは、学習時に組み込んだ場合だけ使えるもので、現在のライブラリにはありません。', dsBh:'使う前に知っておきたいこと', dsBp:'ライブラリが学習しているのは、アーティストが録音した音域と歌い方だけです。そこから大きく外れると音色が不安定になります。レンダリングには計算が必要で、グラフィックボードがあればかなり速くなります。なくても使えますが、時間がかかります。', dsCh:'本人が同意した声だけを合成する', dsCp:'誰でも学習できるからこそ、OpenVPI 版の説明文書は、本人の同意なしに誰かの声を合成することを明確に禁じています。ここのライブラリはすべて、アーティスト本人または所属事務所から正式に依頼を受けて制作したものです。',
  trainH:'歌声を学習させるには？', t1h:'DiffSinger を自分で研究する', t1p:'無料で使える DiffSinger のリポジトリを調べ、自分のグラフィックボードで学習します。OpenUtau 用のライブラリを作る場合は、OpenVPI コミュニティが管理する版が参考になります。', t1a:'DiffSinger オリジナル版', t1b:'OpenVPI 版',
  t2h:'Hikari の自動化プログラムを使う', t2p:'DiffSinger AutoPipe は、Hikari がまとめ直したエンドツーエンドのプログラムです。録音の整理から学習、ライブラリと分析レポートの出力まで自動で行えます。こちらも自分の NVIDIA グラフィックボードが必要です。', t2a:'diffsinger-autopipe へ',
  t3h:'Hikari に学習を依頼する', t3p:'RTX 5090 約14枚分に相当する計算資源にまだ余裕があり、学習の依頼を受け付けています。費用はかかりませんが、人数に限りがあります。', t3n:'数量限定です。予告なく締め切る場合があります。',
  t3c:'フォームを送信する前に、関連するすべての条項を一つずつ確認してください。内容に同意でき、最後まで協力できると判断した場合のみお申し込みください。', t3r:'18歳以上であること、2時間以上のドライボーカルを提供すること、完成したライブラリの無料公開に同意することなどが基本条件です。', t3a:'条項と申込フォームを見る（中国語）',
  aboutH:'Hikari です', ab1:'クリエイター、ミックスエンジニアとして活動し、本業は音楽会社のソフトウェアエンジニアです。フォロワー100万人を超える複数のアーティストのほか、多くの個人勢のライブラリも学習してきました。',
  ab2:'学習の仕組みやツール、プログラムの多くは、ほかのエンジニアの惜しみない貢献に支えられています。完成したライブラリを無料で公開することも、この文化を受け継ぐ取り組みの一つです。', abLink:'経歴と音楽作品',
  s1h:'データ｜歌い手がたくさんの歌を録音する', s1p:'実在の歌手の歌声を録音し、標準的なマスタリングなどの後処理を行ったうえで、音素（phoneme）単位で切り分けて整理します。', s2h:'学習｜ライブラリが歌い方を身につける', s2p:'アテンション機構や畳み込みを用いて学習させ、歌手の歌声と歌い方をライブラリ自身に身につけさせます。', s3h:'編集｜作り手がメロディーと歌詞を書く', s3p:'OpenUtau で音符を並べ、歌い方の細かなニュアンスや抑揚を調整します（調声）。',
  s4h:'レンダリング｜ライブラリがそのとおりに歌う', s4p:'ニューラルネットワークがノイズを少しずつ取り除いて歌声のスペクトルを求め、ボコーダー（Vocoder）が音に変えます。ここに映る旋律は、ページ上部で並べた音符です。役割はあくまで楽器で、作り手の代わりにはなりません。',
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
let lang = window.SITE.lang, t = T[lang];     // 語言在 index.html 開頭決定
const ext = {zh: '', en: '.en', ja: '.ja'};
const docs = () => ({license: FILE + (lang === 'zh' ? 'LICENSE' : `LICENSE${ext[lang]}.txt`), common: `${FILE}TERMS_OF_USE${ext[lang]}.md`, guide: `${FILE}docs/install-guide${ext[lang]}.md`, third: FILE + 'THIRD_PARTY_LICENSES.md', releases: REPO + '/releases'});

const NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'], noteName = m => NAMES[m % 12] + (Math.floor(m / 12) - 1);

/* ---- 首頁的鋼琴捲簾：可以拖曳音符；只有畫面，沒有聲音 ---- */
const ROWS = 8, COLS = 16;
const SONGS = [                              // 語言、歌詞（一個音一個字）、音符 [位置, 列（0 最高）, 長度]；每播完一輪換下一組
  ['ja', 'うたをきかせて', [[0,6,2],[2,4,2],[4,2,3],[7,3,1],[8,1,3],[11,3,2],[13,4,2]]],
  ['zh-Hant', '一起唱首歌吧', [[0,3,2],[2,2,2],[4,5,3],[8,4,2],[10,2,2],[12,1,4]]],
  ['ja', 'そらをとぶゆめ', [[0,5,1],[1,4,2],[3,2,3],[7,1,2],[9,3,1],[10,2,2],[12,5,4]]],
  ['zh-Hant', '讓我唱給你聽', [[0,2,2],[2,1,3],[6,3,2],[8,5,1],[9,4,2],[12,3,3]]],
  ['ja', 'きみとうたいたい', [[0,4,1],[1,3,2],[3,5,2],[6,3,2],[8,1,2],[10,2,1],[11,3,2],[13,1,3]]],
];
const PAPER = '#fff', LANE = '#eeedec', GRID = '#d9d6d4', BAR = '#8f8886', INK = '#231815', LIT = '#ffdc2e', NOTE = '#00a0e9', CURVE = '#e4007f';   // 和 style.css 的 --paper、--lane、--rule、--ink、--mark、--cyan、--magenta 一致
const svg = $('#roll');
let song = 0, edited = false, notes, words;   // edited：訪客改過音符後就不再自動換，免得蓋掉他排的內容
const loadSong = () => { words = [...SONGS[song][1]]; notes = SONGS[song][2].map(n => [...n]); };
loadSong();
let head = 0, last = 0, lit = null, drag = null, tapped = null;
let still = store.get('still') ? store.get('still') === '1' : matchMedia('(prefers-reduced-motion:reduce)').matches;
function drawRoll() {
  const w = svg.clientWidth || 900, h = svg.clientHeight || 280, cw = w / COLS, rh = h / ROWS;
  svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  let s = '', p = '', text = '';
  for (let r = 0; r < ROWS; r++) s += `<rect x="0" y="${r*rh}" width="${w}" height="${rh}" fill="${r % 2 ? PAPER : LANE}"/>`;
  for (let c = 1; c < COLS; c++) s += `<path d="M${c*cw} 0V${h}" stroke="${c % 4 ? GRID : BAR}" stroke-width="${c % 4 ? 1 : 2}"/>`;
  notes.sort((a, b) => a[0] - b[0]).forEach((note, i) => {
    const [c, r, n] = note, x = c*cw + 2, y = r*rh, mid = y + rh/2, on = head >= c && head < c + n, word = words[i] ?? 'ら', wide = [...word].reduce((k, ch) => k + (/[ -~]/.test(ch) ? .6 : 1), 0);
    const size = Math.min(18, rh*.58, (n*cw - 8) / wide);
    s += `<rect class="nt${drag?.note === note ? ' held' : ''}" x="${x}" y="${y + 3}" width="${n*cw - 4}" height="${rh - 6}" rx="4" fill="${on ? LIT : NOTE}"/>`;
    if (size >= 9) text += `<text x="${x + Math.min(10, (n*cw - 4 - wide*size)/2)}" y="${mid + size*.36}" font-size="${size}" fill="${INK}" stroke="${on ? LIT : NOTE}">${esc(word)}</text>`;
    p += `${p ? `S${c*cw - cw*.2} ${mid} ` : 'M'}${c*cw + cw*.3} ${mid}L${(c + n)*cw - cw*.3} ${mid}`;
  });
  svg.innerHTML = s + `<path d="${p}" fill="none" stroke="${CURVE}" stroke-width="3.5" stroke-linecap="round" pointer-events="none"/><g class="words" lang="${SONGS[song][0]}">${text}</g><g id="head" pointer-events="none"><path d="M0 0V${h}" stroke="${INK}" stroke-width="2"/><path d="M-8 0H8L0 12z" fill="${INK}"/></g>`;
  moveHead();
}
const moveHead = () => $('#head')?.setAttribute('transform', `translate(${head / COLS * svg.clientWidth} 0)`);
const noteAt = c => notes.find(n => c >= n[0] && c < n[0] + n[2]);
const free = (c, n, self) => c >= 0 && c + n <= COLS && !notes.some(o => o !== self && c < o[0] + o[2] && c + n > o[0]);
function tick(now) {
  const dt = Math.min(.1, (now - last) / 1000); last = now;
  if (!still && !document.hidden && scrollY < innerHeight) {
    head += dt * 2.4;
    if (head >= COLS) {
      head = 0;
      if (!edited && !drag) {
        song = (song + 1) % SONGS.length; loadSong(); lit = noteAt(0); changed();
        for (const el of svg.querySelectorAll('.nt, .words')) el.animate([{opacity: 0}, {opacity: 1}], 350);
      }
    }
    const n = noteAt(Math.floor(head)) || null;
    if (n !== lit) { lit = n; drawRoll(); } else moveHead();
  }
  requestAnimationFrame(tick);
}
const changed = () => { drawRoll(); drawDiff(); };
const cell = e => { const b = svg.getBoundingClientRect(), k = (v, m) => Math.max(0, Math.min(m - 1, Math.floor(v * m))); return [k((e.clientX - b.left) / b.width, COLS), k((e.clientY - b.top) / b.height, ROWS)]; };
svg.addEventListener('pointerdown', e => {
  if (e.button) return;
  const [c, r] = cell(e), n = noteAt(c), hit = n && n[1] === r;
  drag = {note: hit ? n : null, from: c - (n?.[0] ?? c), c, r, moved: false};
  if (hit) { svg.setPointerCapture(e.pointerId); drawRoll(); }
});
svg.addEventListener('pointermove', e => {
  if (!drag?.note) return;
  const [c, r] = cell(e), n = drag.note, to = c - drag.from;
  if (r === n[1] && (to === n[0] || !free(to, n[2], n))) return;
  if (free(to, n[2], n)) n[0] = to;
  n[1] = r; drag.moved = edited = true; changed();
});
svg.addEventListener('pointerup', e => {
  if (!drag) return;
  const {note, c, r, moved} = drag; drag = null;
  if (note) {
    const twice = !moved && tapped?.note === note && e.timeStamp - tapped.at < 400;
    if (twice) { notes.splice(notes.indexOf(note), 1); edited = true; }
    tapped = moved || twice ? null : {note, at: e.timeStamp};
  } else {                                // 同一時間只有一個音：這一格已有音符時，把它移到點的高度
    const [c2, r2] = cell(e); if (c2 !== c || r2 !== r) return;
    const n = noteAt(c); if (n) n[1] = r; else notes.push([c, r, free(c, 2) ? 2 : 1]);
    edited = true;
  }
  changed();
});
svg.addEventListener('pointercancel', () => { drag = null; drawRoll(); });

/* ---- 從雜訊到歌聲：把捲簾上的旋律畫成頻譜，再依步數混入雜訊 ---- */
const STEPS = 20, HOLD = 14;                 // 算完後停留幾格，再從雜訊重新開始
let step = STEPS, seen = false;
const diff = $('#diff'), DW = diff.width, DH = diff.height, noise = Float32Array.from({length: DW * DH}, () => Math.random());
const COLORS = [[255,255,255],[238,237,236],[160,153,151],[90,80,77],[35,24,21]];   // 白紙到墨色，像印在紙上的聲譜圖
function drawDiff() {
  const a = (Math.min(step, STEPS) / STEPS) ** 1.3, ctx = diff.getContext('2d'), img = ctx.createImageData(DW, DH);
  for (let x = 0; x < DW; x++) {
    const at = x / DW * COLS, n = noteAt(at), inside = n ? Math.min(1, (at - n[0]) * 5, (n[0] + n[2] - at) * 5) : 0, base = n ? 5.5 + (ROWS - n[1]) * .75 + Math.sin(x * .75) * .16 * Math.min(1, at - n[0]) : 0;
    for (let y = 0; y < DH; y++) {
      const f = DH - y; let v = .05 + .05 * noise[y * DW + x];
      if (n) { const k = Math.max(1, Math.round(f / base)), d = (f - k * base) / 1.1; v += inside * Math.exp(-d * d) * (.95 * Math.exp(-f / 48) + .25 * Math.exp(-(((f - 46) / 9) ** 2))); }
      v = Math.min(.999, a * v + (1 - a) * noise[y * DW + x] * .95) * (COLORS.length - 1);
      const i = Math.floor(v), q = v - i, A = COLORS[i], B = COLORS[i + 1], o = (y * DW + x) * 4;
      for (let c = 0; c < 3; c++) img.data[o + c] = A[c] + (B[c] - A[c]) * q;
      img.data[o + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
}
new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(diff);
setInterval(() => {                          // 看得到時才播放；按下「暫停動畫」就停在完成的畫面
  if (still) { if (step !== STEPS) { step = STEPS; drawDiff(); } return; }
  if (!seen || document.hidden) return;
  step = (step + 1) % (STEPS + HOLD); if (step <= STEPS) drawDiff();
}, 130);

/* ---- 聲庫：資料來自 voicebanks.js，由發佈程式產生 ---- */
const fit = b => `object-fit:${b.image.width > b.image.height ? 'cover' : 'contain'}`;
function chart(b) {
  if (!b.pitch.length) return '';
  const max = Math.max(...b.pitch.map(p => p[1])), [lo, hi] = b.range_midi || [0, 0];
  return `<div class="range"><p><span>${esc(t.chart)}</span><output>${esc(t.tipNone)}</output></p><div class="bars">${b.pitch.map(([m, s]) => `<button type="button" tabindex="-1" class="${m >= lo && m <= hi ? 'in' : ''}" data-m="${+m}" data-s="${+s}" aria-label="${esc(t.tip(noteName(m), Math.round(s)))}"><i style="height:${(s / max * 100).toFixed(1)}%"></i></button>`).join('')}</div><div class="ticks"><span>${noteName(b.pitch[0][0])}</span><span>${noteName(b.pitch[b.pitch.length - 1][0])}</span></div></div>`;
}
/* 用途標示：由發佈程式依個別規約的「使用範圍」判斷，寫在 voicebanks.js 的 usage */
const MARK = {yes: '<circle cx="12" cy="12" r="7.5"/>', ask: '<path d="M12 4.5l8 14.5H4z"/>', no: '<path d="M5.5 5.5l13 13m0-13l-13 13"/>', null: '<path d="M6 12h12"/>'};
const usage = b => !b.usage ? '' : `<div class="usage"><p><b>${esc(t.usesH)}</b>${link(b.terms[lang], t.usesMore)}</p><ul>${Object.entries(t.uses).map(([k, [name, eg]]) => { const s = b.usage[k] ?? 'null'; return `<li class="${s}"><span>${esc(name)}</span><strong><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">${MARK[s]}</svg>${esc(t.may[s])}</strong><small>${esc(eg)}</small></li>`; }).join('')}</ul></div>`;
/* 技術規格：預設收合，內容由發佈程式依 artist.yaml 的 specs 產生 */
const specs = b => !b.specs ? '' : `<details class="specs"><summary>${esc(t.specH)}</summary><dl>${b.specs[lang].map(([k, v, key]) => `<div><dt>${esc(k.slice(0, -1))}<span>${esc(k.slice(-1))}${window.SPEC_HELP?.[lang][key] ? `<button type="button" class="info-i" data-help="${esc(key)}" aria-label="${esc(t.helpFor(k))}" aria-describedby="tip">i</button>` : ''}</span></dt><dd>${esc(v)}</dd></div>`).join('')}</dl></details>`;
/* ⓘ 的說明泡泡：滑鼠移過去、鍵盤選到或點一下就顯示；內容在 specs.js */
const tip = Object.assign(document.createElement('div'), {id: 'tip', hidden: true}); tip.setAttribute('role', 'tooltip'); document.body.append(tip);
let tipOf = null;
const hideTip = () => { tip.hidden = true; tipOf = null; };
function showTip(b) {
  tipOf = b; tip.textContent = window.SPEC_HELP[lang][b.dataset.help]; tip.hidden = false; placeTip();
}
function placeTip() {
  const r = tipOf.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, full = document.documentElement.clientWidth;
  tip.style.left = Math.max(12, Math.min(r.left + r.width / 2 - w / 2, full - w - 12)) + 'px';
  tip.style.top = (r.bottom + 8 + h > innerHeight ? r.top - h - 8 : r.bottom + 8) + 'px';   // 下方放不下時改放上方
}
const iconAt = e => e.target.closest?.('.info-i');
$('#bankList').addEventListener('pointerover', e => { const b = iconAt(e); if (b && e.pointerType === 'mouse') showTip(b); });
$('#bankList').addEventListener('pointerout', e => { if (iconAt(e) && e.pointerType === 'mouse') hideTip(); });
$('#bankList').addEventListener('focusin', e => { const b = iconAt(e); if (b?.matches(':focus-visible')) showTip(b); });
$('#bankList').addEventListener('focusout', hideTip);
$('#bankList').addEventListener('click', e => { const b = iconAt(e); if (b) showTip(b); });
document.addEventListener('pointerdown', e => { if (tipOf && iconAt(e) !== tipOf) hideTip(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') hideTip(); });
addEventListener('scroll', () => {                    // 捲動時跟著圖示移動，圖示離開畫面就關閉
  if (!tipOf) return;
  const r = tipOf.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) hideTip(); else placeTip();
}, {passive: true});
const named = (o, key) => lang === 'en' && o[key + '_en'] || o[key];  // 英文版使用英文名稱
const releaseDate = b => b.release_date && new Date(b.release_date).toLocaleDateString({zh: 'zh-TW', en: 'en-US', ja: 'ja-JP'}[lang], {dateStyle: 'long', timeZone: 'UTC'});
/* 試聽：mp3 由發佈程式用 OpenUtau 渲染。同時只播放一個，按下播放才下載 */
const player = new Audio(), clock = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
let demoOf = null, demoFailed = false; player.preload = 'none';
const demo = b => !b.demo ? '' : `<div class="demo" data-demo="${esc(b.id)}"><button type="button"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path class="p" d="M8 5v14l11-7z"/><path class="s" d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button>
  <div><span class="state"></span><b>${esc(b.demo.title[lang])}</b><small>${esc(b.demo.credit[lang])}</small><input type="range" min="0" max="1000" value="0" aria-label="${esc(t.demoSeek)}" disabled></div></div>`;
function drawDemo() {
  for (const el of $$('.demo')) {
    const b = BANKS.find(x => x.id === el.dataset.demo), mine = demoOf === b.id, on = mine && !player.paused && !demoFailed, bar = el.querySelector('input'), length = mine && player.duration || 0;
    el.classList.toggle('on', on); el.querySelector('button').setAttribute('aria-label', (on ? t.demoStop : t.demoPlay)(b.demo.title[lang]));
    bar.disabled = !length; bar.value = length ? player.currentTime / length * 1000 : 0; bar.setAttribute('aria-valuetext', clock(length ? player.currentTime : 0));
    el.querySelector('.state').textContent = mine && demoFailed ? t.demoFail : length ? `${clock(player.currentTime)} / ${clock(length)}` : t.demoBy;
  }
}
for (const e of ['play', 'pause', 'ended', 'timeupdate', 'durationchange', 'seeked']) player.addEventListener(e, drawDemo);
$('#bankList').addEventListener('click', e => {
  const el = e.target.closest('.demo'); if (!el || !e.target.closest('button')) return;
  const id = el.dataset.demo; demoFailed = false;
  if (demoOf === id && !player.paused && !player.error) return player.pause();
  if (demoOf !== id || player.error) { demoOf = id; player.src = BANKS.find(b => b.id === id).demo.src; }
  player.play().catch(err => { if (err.name !== 'AbortError') { demoFailed = true; drawDemo(); } });
});
$('#bankList').addEventListener('input', e => { if (e.target.closest('.demo') && player.duration) player.currentTime = e.target.value / 1000 * player.duration; });
function drawBanks() {
  hideTip();
  $('#bankList').innerHTML = BANKS.map(b => {
    const open = b.status === 'public', limit = b.restrictions?.[lang];
    const stage = b.image ? `<img class="art" loading="lazy" src="${esc(b.image.src)}" alt="${esc(named(b, 'name'))}" style="${fit(b)}"><small>${esc(t.art(named(b, 'name'), named(b.image, 'owner')))}</small>`
      : `<div class="soon"><div class="eq" aria-hidden="true">${'<i></i>'.repeat(9)}</div>${esc(t.soon)}</div>`;
    const facts = [[t.lang, b.language[lang]], [t.range, b.range], [t.singer, b.singer], [t.phonemizer, b.phonemizer], [t.version, `${b.version}（${b.framework}）`], [t.released, releaseDate(b)]];
    const key = esc(b.id.replace('/', '-'));   // 代表色寫在 style.css 的 [data-bank=…]
    return `<article class="bank" id="${key}" data-bank="${key}"><div class="stage"><p class="obi"><b>${esc(t.by(named(b, 'artist')))}</b><span>${esc(b.language[lang])} ${esc(b.version)}</span></p>${stage}</div><div class="info"><h3>${esc(named(b, 'name'))}</h3>${demo(b)}
      <dl class="facts">${facts.filter(f => f[1]).map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>${usage(b)}${chart(b)}${specs(b)}
      <p class="go">${open ? `<a class="btn" href="${esc(b.release_url)}">${esc(t.go)}</a>` : `<span class="btn off">${esc(t.soon)}</span>`}${link(b.terms[lang], t.terms)}${link(b.page, t.more)}</p>
      ${open ? `<p class="note">${esc(t.agree)}</p>` : ''}${limit ? `<p class="note"><b>${esc(t.limit)}</b>${esc(limit)}</p>` : ''}</div></article>`;
  }).join('') || `<p>${esc(t.none2)}</p>`;
  drawDemo();
  const seen = new Set();
  $('#contacts').innerHTML = BANKS.filter(b => !seen.has(b.artist) && seen.add(b.artist)).map(b => {
    const mail = /^[^\s@]+@[^\s@]+$/.test(b.contact || ''), web = /^https?:/.test(b.website || '');
    return `<li><b>${esc(named(b, 'artist'))}</b>${b.contact ? (mail ? link('mailto:' + b.contact, b.contact) : /^https?:/.test(b.contact) ? link(b.contact, b.contact) : `<span>${esc(b.contact)}</span>`) : `<span>${esc(t.none)}</span>`}${web ? link(b.website, t.site) : ''}</li>`; }).join('');
}
$('#bankList').addEventListener('click', e => { const b = e.target.closest('.bars button'); if (b) show(b); });
$('#bankList').addEventListener('pointerover', e => { const b = e.target.closest('.bars button'); if (b) show(b); });
function show(b) { const r = b.closest('.range'); r.querySelector('.hit')?.classList.remove('hit'); b.classList.add('hit'); r.querySelector('output').textContent = t.tip(noteName(+b.dataset.m), Math.round(b.dataset.s)); }

/* ---- 音域工具：比對歌曲音域和各聲庫的建議音域，算出最少要移幾個半音 ---- */
const lo = $('#lo'), hi = $('#hi'), LOW = +lo.min, SPAN = +lo.max - LOW + 1, bar = (a, b) => `left:${(a - LOW) / SPAN * 100}%;width:${(b - a + 1) / SPAN * 100}%`;
$('#keys').innerHTML = [...Array(SPAN)].map((_, i) => `<i class="${NAMES[(LOW + i) % 12].includes('#') ? 'black' : ''}">${(LOW + i) % 12 ? '' : `<small>${noteName(LOW + i)}</small>`}</i>`).join('');
function drawFit() {
  const a = +lo.value, b = +hi.value;
  lo.style.zIndex = a > LOW + SPAN / 2 ? 1 : '';      // 兩個圓點重疊時，讓還有空間移動的那個在上面
  $('#songBar').style = bar(a, b); $('#songOut').textContent = `${noteName(a)}～${noteName(b)}`;
  lo.setAttribute('aria-label', t.loA); hi.setAttribute('aria-label', t.hiA); lo.setAttribute('aria-valuetext', noteName(a)); hi.setAttribute('aria-valuetext', noteName(b));
  $('#fitBanks').innerHTML = BANKS.filter(k => k.range_midi).map(k => {
    const [x, y] = k.range_midi, over = (b - a) - (y - x), shift = over > 0 ? null : a < x ? x - a : b > y ? y - b : 0;
    const say = shift === null ? t.fitWide(over) : shift ? t.fitShift(shift) : t.fitOk;
    return `<div class="lane" data-bank="${esc(k.id.replace('/', '-'))}"><b>${esc(named(k, 'name'))}${k.status === 'public' ? '' : `<small>${esc(t.fitSoon)}</small>`}</b><div class="track"><i style="${bar(x, y)}"></i></div><span>${esc(k.range)}</span><p class="${shift === 0 ? 'yes' : ''}">${esc(say)}${shift ? `<button type="button" data-shift="${shift}" aria-label="${esc(`${t.apply} ${named(k, 'name')}`)}">${esc(t.apply)}</button>` : ''}</p></div>`;
  }).join('');
}
lo.oninput = () => { if (+lo.value > +hi.value) lo.value = hi.value; drawFit(); };
hi.oninput = () => { if (+hi.value < +lo.value) hi.value = lo.value; drawFit(); };
$('#fitBanks').onclick = e => { const n = +e.target.dataset.shift; if (n) { lo.value = +lo.value + n; hi.value = +hi.value + n; drawFit(); lo.focus({preventScroll: true}); } };
$('#fit').hidden = !BANKS.some(k => k.range_midi);

/* ---- 來源標示：格式取自個別規約，由發佈程式寫進 voicebanks.js ---- */
const CREDITS = BANKS.filter(b => b.status === 'public' && b.credit?.text), creditText = $('#creditText'), copy = $('#copy');
let credit = 0, copiedAt = 0;
function drawCredit() {
  const b = CREDITS[credit]; $('#credit').hidden = !b; if (!b) return;
  creditText.value = [b.credit.text, b.credit.note?.[lang]].filter(Boolean).join('\n'); copy.textContent = t.copy;
  const pickBank = $('#creditPick'); pickBank.hidden = CREDITS.length < 2; pickBank.setAttribute('aria-label', t.creditFor);
  pickBank.innerHTML = CREDITS.map((k, i) => `<button type="button" data-i="${i}" aria-pressed="${i === credit}">${esc(named(k, 'name'))}</button>`).join('');
}
$('#creditPick').onclick = e => { const b = e.target.closest('button'); if (b) { credit = +b.dataset.i; drawCredit(); $(`#creditPick [data-i="${credit}"]`).focus(); } };
copy.onclick = async () => {
  try { await navigator.clipboard.writeText(creditText.value); } catch { creditText.select(); if (!document.execCommand('copy')) return; }
  copy.textContent = t.copied; clearTimeout(copiedAt); copiedAt = setTimeout(() => { copy.textContent = t.copy; }, 2000);
};

/* ---- 這樣用可以嗎？：問答寫在 uses.js ---- */
let use = 0;
function drawUses() {
  const rows = window.USES[lang], [answer, , text, basis, allowed] = rows[use], next = {ask: ['#contact', t.toContact], bank: ['#banks', t.toBanks]}[answer];
  const all = answer === 'bank' && allowed && window.VOICEBANKS.every(b => b.usage?.platform_revenue === 'yes');   // 每個聲庫都允許平台收益時，直接回答「可以」
  const kind = all ? 'ok' : answer, why = all ? allowed : text;
  $('#uses').setAttribute('aria-label', t.usesA);
  $('#uses').innerHTML = rows.map(([, q], i) => `<button type="button" data-i="${i}" aria-pressed="${i === use}">${esc(q)}</button>`).join('');
  $('#answer').className = 'answer ' + kind;
  $('#answer').innerHTML = `<strong>${esc(t.ans[kind])}</strong><p>${esc(why)}</p><p class="basis">${esc(t.basis + basis)}</p><p class="links">${next ? link(...next) : ''}${link(docs().common, t.readTerms)}</p>`;
}
$('#uses').onclick = e => { const b = e.target.closest('button'); if (b) { use = +b.dataset.i; drawUses(); $(`#uses [data-i="${use}"]`).focus({preventScroll: true}); $('#answer').scrollIntoView({block: 'nearest'}); } };   // 手機上答案在按鈕下方，捲到看得見的位置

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

/* ---- 軟體比較：資料在 engines.js。平板和手機只顯示 OpenUtau 和選到的那一個 ---- */
let pick = 1;
function drawCompare() {
  const {products: P, rows, checked} = window.ENGINES, cls = i => i === 0 ? 'own' : i === pick ? '' : 'away';
  const cell = s => { const [a, ...more] = s.split('|'); return `${more.length ? `<b>${esc(a)}</b>` : esc(a)}${more.map(m => `<small>${esc(m)}</small>`).join('')}`; };
  $('#cmp').innerHTML = `<thead><tr><th scope="col" aria-label="${esc(t.item)}"></th>${P.map((p, i) => `<th scope="col" class="${cls(i)}"><a href="${esc(p.url)}"><img class="${p.dark ? 'dark' : p.wide ? 'wide' : ''}" src="${esc(p.logo)}" alt="" width="44" height="44"><span>${esc(p.name)}</span></a></th>`).join('')}</tr></thead><tbody>${rows[lang].map(([h, ...c]) => `<tr><th scope="row">${esc(h)}</th>${c.map((x, i) => `<td class="${cls(i)}">${cell(x)}</td>`).join('')}</tr>`).join('')}</tbody>`;
  $('#pick').setAttribute('aria-label', t.pick);
  $('#pick').innerHTML = P.slice(1).map((p, i) => `<button type="button" data-i="${i + 1}" aria-pressed="${i + 1 === pick}">${esc(p.name)}</button>`).join('');
  $('#cmpNote').textContent = t.cmpNote(checked[lang]);
}
$('#pick').onclick = e => { const b = e.target.closest('button'); if (b) { pick = +b.dataset.i; drawCompare(); $(`#pick [data-i="${pick}"]`).focus(); } };

/* ---- 動畫與語言 ---- */
function drawGifs() {
  for (const g of $$('[data-gif]')) g.innerHTML = `<img src="gif/${g.dataset.gif}.${still ? 'png' : 'gif'}" width="480" height="320" loading="lazy" alt="">`;
  document.documentElement.classList.toggle('still', still);
  $('#motion').textContent = still ? t.resume : t.pause;
}
$('#motion').onclick = () => { still = !still; store.set('still', still ? '1' : '0'); drawGifs(); };
function setLang(l) {
  lang = l; t = T[l]; window.SITE.font(l); document.documentElement.lang = {zh: 'zh-Hant', en: 'en', ja: 'ja'}[l];
  for (const e of L) e.textContent = t[e.dataset.t] ?? T.zh[e.dataset.t];
  $('.sung').dataset.text = t.h1;   // 標題上層的填色字，文字由 CSS 從這裡讀取
  for (const b of $$('[data-lang]')) b.setAttribute('aria-pressed', b.dataset.lang === l);
  document.title = t.title; $('.top nav').setAttribute('aria-label', t.menu);
  const d = docs(), row = (...k) => k.map(x => link(d[x], t[x])).join('');
  $('#license').href = d.license; $('#common').href = d.common; $('#termsLinks').innerHTML = row('common', 'license'); $('#installLinks').innerHTML = row('guide'); $('#footLinks').innerHTML = row('license', 'common', 'guide', 'third', 'releases');
  $('#motion').textContent = still ? t.resume : t.pause;
  $('#play')?.setAttribute('aria-label', t.livePlay); const live = $('#screen iframe'); if (live) live.title = t.livePlay;
  drawBanks(); drawCompare(); drawStars(); drawDiff(); drawFit(); drawCredit(); drawUses();
}
for (const b of $$('[data-lang]')) b.onclick = () => { store.set('lang', b.dataset.lang); setLang(b.dataset.lang); };
setLang(lang); drawGifs(); drawRoll(); loadStars();
new ResizeObserver(drawRoll).observe(svg); requestAnimationFrame(n => { last = n; tick(n); });
const spy = new IntersectionObserver(es => { for (const e of es) $(`.top nav a[href="#${e.target.id}"]`)?.classList.toggle('on', e.isIntersecting); }, {rootMargin: '-45% 0px -50%'});
for (const s of $$('section[id]')) spy.observe(s);
}
