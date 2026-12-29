// 歌聲合成軟體比較表。價格和功能會變動，修改時三種語言要一起改，並更新 checked 的年月。
// 每一格用「|」分行：第一段是重點，後面是補充說明。
window.ENGINES = {
  checked: {zh: '2026 年 12 月', en: 'December 2026', ja: '2026年12月'},
  products: [
    {name: 'OpenUtau', url: 'https://www.openutau.com/', logo: 'logos/openutau.svg'},
    {name: 'VOCALOID', url: 'https://www.vocaloid.com/', logo: 'logos/vocaloid.png'},
    {name: 'Synthesizer V', url: 'https://dreamtonics.com/synthesizerv/', logo: 'logos/synthesizerv.svg'},
    {name: 'VoiSona', url: 'https://voisona.com/', logo: 'logos/voisona.svg'},
    {name: 'ACE Studio', url: 'https://acestudio.ai/', logo: 'logos/acestudio.png', dark: true},
  ],
  rows: {
    zh: [
      ['開發者', '社群開源專案', 'Yamaha', 'Dreamtonics', 'Techno-Speech', '時域科技（Timedomain）'],
      ['國別', '開源社群|不限國家', '日本', '日本|華人在日設立', '日本', '中國'],
      ['編輯器', '免費、開源', '付費|有試用版', '付費|第 2 版起沒有免費版，改提供試用版', '免費', '付費|訂閱或買斷'],
      ['聲庫來源', '大量免費聲庫|也有付費聲庫', '多為廠商販售', '多為廠商販售', '多為廠商販售', '官方 AI 聲庫|與歌手合作授權'],
      ['誰能做聲庫', '任何人都可以', '簽約開發廠商', '簽約開發廠商', '簽約開發廠商', '付費會員|可以訓練自己的聲音'],
      ['AI 聲庫', 'DiffSinger 等開源模型', 'VOCALOID:AI|VOCALOID6 起', '以 AI 聲庫為主力', '全部為 AI 聲庫|CeVIO AI 的歌唱技術延伸', '全部為 AI 聲庫|在雲端運算'],
      ['技術', '依聲庫而定|傳統 UTAU 聲庫：取樣拼接 + DSP|DiffSinger：神經網路', '混合|傳統聲庫：取樣拼接 + DSP|VOCALOID:AI：神經網路', '混合|神經網路結合 DSP，推論速度快', '神經網路', '神經網路'],
    ],
    en: [
      ['Developer', 'Open source community', 'Yamaha', 'Dreamtonics', 'Techno-Speech', 'Timedomain'],
      ['Country', 'Open source community|Not tied to a country', 'Japan', 'Japan|Founder of Chinese origin', 'Japan', 'China'],
      ['Editor', 'Free and open source', 'Paid|Trial available', 'Paid|No free edition since version 2, trial available', 'Free', 'Paid|Subscription or one-time purchase'],
      ['Where voicebanks come from', 'Many free voicebanks|Some are paid', 'Mostly sold by companies', 'Mostly sold by companies', 'Mostly sold by companies', 'Official AI voices|Licensed from singers'],
      ['Who can make one', 'Anyone', 'Contracted developers', 'Contracted developers', 'Contracted developers', 'Paying members|Can train their own voice'],
      ['AI voicebanks', 'DiffSinger and other open source models', 'VOCALOID:AI|Since VOCALOID6', 'Mainly AI voicebanks', 'All AI voicebanks|Extends the singing technology of CeVIO AI', 'All AI voicebanks|Processed in the cloud'],
      ['Technology', 'Depends on the voicebank|Classic UTAU: sample concatenation + DSP|DiffSinger: neural network', 'Hybrid|Classic: sample concatenation + DSP|VOCALOID:AI: neural network', 'Hybrid|Neural network with DSP for fast rendering', 'Neural network', 'Neural network'],
    ],
    ja: [
      ['開発元', 'オープンソースコミュニティ', 'ヤマハ', 'Dreamtonics', 'テクノスピーチ', 'Timedomain（時域科技）'],
      ['国', 'オープンソース|国を問わない', '日本', '日本|中国系の創業者が日本で設立', '日本', '中国'],
      ['エディター', '無料・オープンソース', '有料|体験版あり', '有料|バージョン2から無料版はなく、体験版を提供', '無料', '有料|サブスクリプションまたは買い切り'],
      ['ライブラリの入手先', '無料ライブラリが多数|有料のものもある', '主に企業が販売', '主に企業が販売', '主に企業が販売', '公式の AI ライブラリ|歌手からの許諾'],
      ['作れる人', '誰でも', '契約した開発企業', '契約した開発企業', '契約した開発企業', '有料会員|自分の声を学習できる'],
      ['AI ライブラリ', 'DiffSinger などのオープンソースモデル', 'VOCALOID:AI|VOCALOID6 から', 'AI ライブラリが中心', 'すべて AI|CeVIO AI の歌唱技術を発展', 'すべて AI|クラウドで処理'],
      ['技術', 'ライブラリによる|従来の UTAU：波形接続 + DSP|DiffSinger：ニューラルネットワーク', 'ハイブリッド|従来：波形接続 + DSP|VOCALOID:AI：ニューラルネットワーク', 'ハイブリッド|ニューラルネットワークと DSP の組み合わせで高速', 'ニューラルネットワーク', 'ニューラルネットワーク'],
    ],
  },
};
