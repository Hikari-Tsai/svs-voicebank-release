// 歌聲合成軟體比較表。價格和功能會變動，修改時三種語言要一起改，並更新 checked 的年月。
// 每一格用「|」分行：第一段是重點，後面是補充說明。
window.ENGINES = {
  checked: {zh: '2026 年 12 月', en: 'December 2026', ja: '2026年12月'},
  products: [
    {name: 'OpenUtau', url: 'https://www.openutau.com/', logo: 'logos/openutau.svg'},
    {name: 'VOCALOID', url: 'https://www.vocaloid.com/', logo: 'logos/vocaloid.png'},
    {name: 'Synthesizer V', url: 'https://dreamtonics.com/synthesizerv/', logo: 'logos/synthesizerv.svg'},
    {name: 'CeVIO AI', url: 'https://cevio.jp/', logo: 'logos/cevioai.png', wide: true},
    {name: 'VoiSona', url: 'https://voisona.com/', logo: 'logos/voisona.svg'},
    {name: 'VOICEVOX', url: 'https://voicevox.hiroshiba.jp/', logo: 'logos/voicevox.png'},
    {name: 'ACE Studio', url: 'https://acestudio.ai/', logo: 'logos/acestudio.png', dark: true},
  ],
  rows: {
    zh: [
      ['開發者', '社群免費專案', 'Yamaha', 'Dreamtonics', 'CeVIO 專案|歌唱引擎由 Techno-Speech 提供', 'Techno-Speech', 'Hiroshiba Kazuyuki|與社群共同開發', '時域科技（Timedomain）'],
      ['國別', '社群開發|不限國家', '日本', '日本|華人在日設立', '日本', '日本', '日本', '中國'],
      ['編輯器', '免費', '付費|有試用版', '付費|第 2 版起沒有免費版，改提供試用版', '付費|僅支援 Windows', '免費', '免費|支援 Windows、macOS、Linux', '付費|訂閱或買斷'],
      ['聲庫來源', '大量免費聲庫|也有付費聲庫', '多為廠商販售', '多為廠商販售', '多為廠商販售', '多為廠商販售', '內建免費聲庫|各角色另有使用規約', '官方 AI 聲庫|與歌手合作授權'],
      ['代表性聲庫', '重音 Teto、波音 Ritsu、桃音 Momo', '初音未來、鏡音鈴・連、巡音流歌、GUMI', '重音 Teto、夏語遙、小春六花', '可不（KAFU）、IA、佐藤莎莎拉', '知聲（Chis-A）、田中傘、機流音', '俊達萌、四國玫碳、波音 Ritsu', '官方提供 140 多種聲音'],
      ['誰能做聲庫', '任何人都可以', '簽約開發廠商', '簽約開發廠商', '合作開發廠商', '簽約開發廠商', '可洽詢官方製作|個人和公司都可以', '付費會員|可以訓練自己的聲音'],
      ['AI 聲庫', 'DiffSinger 等免費模型', 'VOCALOID:AI|VOCALOID6 起', '以 AI 聲庫為主力', '全部為 AI 聲庫', '全部為 AI 聲庫|CeVIO AI 的歌唱技術延伸', '全部為 AI 聲庫|以文字轉語音為主，也能唱歌', '全部為 AI 聲庫|在雲端運算'],
      ['技術', '依聲庫而定|傳統 UTAU 聲庫：取樣拼接 + DSP|DiffSinger：神經網路', '混合|傳統聲庫：取樣拼接 + DSP|VOCALOID:AI：神經網路', '混合|神經網路結合 DSP，推論速度快', '神經網路', '神經網路', '神經網路|「哼唱」功能讓說話的聲音也能唱歌', '神經網路'],
    ],
    en: [
      ['Developer', 'Free community project', 'Yamaha', 'Dreamtonics', 'CeVIO Project|Singing engine by Techno-Speech', 'Techno-Speech', 'Hiroshiba Kazuyuki|Developed with the community', 'Timedomain'],
      ['Country', 'Community developed|Not tied to a country', 'Japan', 'Japan|Founder of Chinese origin', 'Japan', 'Japan', 'Japan', 'China'],
      ['Editor', 'Free', 'Paid|Trial available', 'Paid|No free edition since version 2, trial available', 'Paid|Windows only', 'Free', 'Free|Windows, macOS and Linux', 'Paid|Subscription or one-time purchase'],
      ['Where voicebanks come from', 'Many free voicebanks|Some are paid', 'Mostly sold by companies', 'Mostly sold by companies', 'Mostly sold by companies', 'Mostly sold by companies', 'Free voicebanks included|Each character has its own terms', 'Official AI voices|Licensed from singers'],
      ['Well-known voicebanks', 'Kasane Teto, Namine Ritsu, Momone Momo', 'Hatsune Miku, Kagamine Rin & Len, Megurine Luka, GUMI', 'Kasane Teto, Xia Yu Yao, Koharu Rikka', 'KAFU, IA, Sato Sasara', 'Chis-A, Tanaka San, Kirune', 'Zundamon, Shikoku Metan, Namine Ritsu', 'Over 140 official voices'],
      ['Who can make one', 'Anyone', 'Contracted developers', 'Contracted developers', 'Partner developers', 'Contracted developers', 'By request to the developer|Individuals and companies', 'Paying members|Can train their own voice'],
      ['AI voicebanks', 'DiffSinger and other free models', 'VOCALOID:AI|Since VOCALOID6', 'Mainly AI voicebanks', 'All AI voicebanks', 'All AI voicebanks|Extends the singing technology of CeVIO AI', 'All AI voicebanks|Mainly text-to-speech, also sings', 'All AI voicebanks|Processed in the cloud'],
      ['Technology', 'Depends on the voicebank|Classic UTAU: sample concatenation + DSP|DiffSinger: neural network', 'Hybrid|Classic: sample concatenation + DSP|VOCALOID:AI: neural network', 'Hybrid|Neural network with DSP for fast rendering', 'Neural network', 'Neural network', 'Neural network|Humming feature lets speaking voices sing', 'Neural network'],
    ],
    ja: [
      ['開発元', 'コミュニティの無料プロジェクト', 'ヤマハ', 'Dreamtonics', 'CeVIO プロジェクト|歌声合成エンジンはテクノスピーチが提供', 'テクノスピーチ', 'Hiroshiba Kazuyuki|コミュニティと共同開発', 'Timedomain（時域科技）'],
      ['国', 'コミュニティ開発|国を問わない', '日本', '日本|中国系の創業者が日本で設立', '日本', '日本', '日本', '中国'],
      ['エディター', '無料', '有料|体験版あり', '有料|バージョン2から無料版はなく、体験版を提供', '有料|Windows のみ対応', '無料', '無料|Windows、macOS、Linux 対応', '有料|サブスクリプションまたは買い切り'],
      ['ライブラリの入手先', '無料ライブラリが多数|有料のものもある', '主に企業が販売', '主に企業が販売', '主に企業が販売', '主に企業が販売', '無料ライブラリを内蔵|キャラクターごとに規約あり', '公式の AI ライブラリ|歌手からの許諾'],
      ['代表的なライブラリ', '重音テト、波音リツ、桃音モモ', '初音ミク、鏡音リン・レン、巡音ルカ、GUMI', '重音テト、夏語遙、小春六花', '可不（KAFU）、IA、さとうささら', '知声（Chis-A）、田中傘、機流音', 'ずんだもん、四国めたん、波音リツ', '公式の声が140種類以上'],
      ['作れる人', '誰でも', '契約した開発企業', '契約した開発企業', '提携する開発企業', '契約した開発企業', '公式に制作を相談|個人・法人とも可', '有料会員|自分の声を学習できる'],
      ['AI ライブラリ', 'DiffSinger などの無料モデル', 'VOCALOID:AI|VOCALOID6 から', 'AI ライブラリが中心', 'すべて AI', 'すべて AI|CeVIO AI の歌唱技術を発展', 'すべて AI|読み上げが中心で、歌唱にも対応', 'すべて AI|クラウドで処理'],
      ['技術', 'ライブラリによる|従来の UTAU：波形接続 + DSP|DiffSinger：ニューラルネットワーク', 'ハイブリッド|従来：波形接続 + DSP|VOCALOID:AI：ニューラルネットワーク', 'ハイブリッド|ニューラルネットワークと DSP の組み合わせで高速', 'ニューラルネットワーク', 'ニューラルネットワーク', 'ニューラルネットワーク|ハミング機能で喋り声でも歌える', 'ニューラルネットワーク'],
    ],
  },
};
