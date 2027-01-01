// 由 scripts/svsrel.py 自動產生，請不要手動修改。
window.VOICEBANKS = [
  {
    "id": "colamoon/zh-normal",
    "name": "可樂月月",
    "name_en": "Cola Moon",
    "artist": "可樂月月",
    "artist_en": "Cola Moon",
    "status": "public",
    "version": "v2.1",
    "framework": "DiffSinger",
    "language": {
      "zh": "中文",
      "en": "Chinese",
      "ja": "中国語"
    },
    "singer": "可樂月月",
    "phonemizer": "DIFFS ZH",
    "range": "G3～C5",
    "range_midi": [55, 72],
    "release_date": "2026-12-30",
    "release_url": "https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/colamoon-zh-normal-v2.1",
    "page": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/colamoon/zh-normal/VOICEBANK.md",
    "terms": {
      "zh": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/colamoon/zh-normal/TERMS.md",
      "en": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/colamoon/zh-normal/TERMS.en.md",
      "ja": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/colamoon/zh-normal/TERMS.ja.md"
    },
    "restrictions": null,
    "specs": {
      "zh": [
        [
          "編碼器（層 × 寬）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic 主幹（層 × 寬）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch 主幹（層 × 寬）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音長預測",
          "注意力式（attn）",
          "duration_predictor"
        ],
        [
          "音素數",
          "64",
          "phonemes"
        ],
        [
          "合併的音素",
          "無",
          "merged_phoneme_groups"
        ],
        [
          "聲碼器",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "訓練移調範圍",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic 參數量",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance 參數量",
          "26.9M",
          "variance_params"
        ],
        [
          "訓練步數（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "取樣率 / 梅爾頻帶數",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "en": [
        [
          "Encoder (layers × width)",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic backbone (layers × width)",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch backbone (layers × width)",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "Duration predictor",
          "attention (attn)",
          "duration_predictor"
        ],
        [
          "Phonemes",
          "64",
          "phonemes"
        ],
        [
          "Merged phonemes",
          "None",
          "merged_phoneme_groups"
        ],
        [
          "Vocoder",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "Pitch shift range in training",
          "-5 ~ +5 semitones",
          "pitch_shift_range"
        ],
        [
          "Acoustic parameters",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance parameters",
          "26.9M",
          "variance_params"
        ],
        [
          "Training steps (acoustic / variance)",
          "100k / 80k",
          "training_steps"
        ],
        [
          "Sample rate / mel bands",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "ja": [
        [
          "エンコーダー（層数 × 幅）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音素長の予測",
          "アテンション（attn）",
          "duration_predictor"
        ],
        [
          "音素数",
          "64",
          "phonemes"
        ],
        [
          "統合した音素",
          "なし",
          "merged_phoneme_groups"
        ],
        [
          "ボコーダー",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "学習時の移調範囲",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic パラメーター数",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance パラメーター数",
          "26.9M",
          "variance_params"
        ],
        [
          "学習ステップ数（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "サンプリング周波数 / メルバンド数",
          "44.1 kHz / 128",
          "audio"
        ]
      ]
    },
    "usage": {
      "non_commercial": "yes",
      "platform_revenue": "yes",
      "commercial_release": "ask"
    },
    "credit": {
      "text": "Vocal：可樂月月 SVS 聲庫（可樂月月 v2.1 / DiffSinger）",
      "note": {
        "zh": "本作品為合成歌聲，非可樂月月本人演唱",
        "en": "This work uses synthesized singing and is not performed by Cola Moon.",
        "ja": "本作品は合成音声による歌唱であり、可樂月月本人の歌唱ではありません。"
      }
    },
    "contact": "colamoonie@gmail.com",
    "website": "https://lnk.bio/colamoonie",
    "demo": {
      "src": "demos/colamoon-zh-normal.mp3?v=c5a19b553fc6e456",
      "title": {
        "zh": "熱愛105°C的你",
        "en": "熱愛105°C的你 (Super Idol)",
        "ja": "熱愛105°Cの君"
      },
      "credit": {
        "zh": "詞曲：阿肆",
        "en": "Lyrics and music: A Si (阿肆)",
        "ja": "作詞・作曲：阿肆"
      }
    },
    "image": {
      "src": "voicebanks/colamoon-zh-normal.png",
      "width": 1417,
      "height": 2000,
      "owner": "可樂月月",
      "owner_en": "Cola Moon"
    },
    "pitch": [
      [52, 6.4],
      [53, 25.5],
      [54, 45.3],
      [55, 69.9],
      [56, 118.3],
      [57, 152.3],
      [58, 212.8],
      [59, 224.9],
      [60, 368.0],
      [61, 314.8],
      [62, 377.1],
      [63, 365.8],
      [64, 430.2],
      [65, 437.9],
      [66, 360.9],
      [67, 353.6],
      [68, 356.6],
      [69, 295.2],
      [70, 165.7],
      [71, 103.2],
      [72, 70.3],
      [73, 36.1],
      [74, 11.1],
      [75, 5.5],
      [76, 2.6]
    ]
  },
  {
    "id": "luoying/ja-normal",
    "name": "月洛櫻",
    "name_en": "Luoying",
    "artist": "月洛櫻",
    "artist_en": "Luoying",
    "status": "public",
    "version": "v1.1",
    "framework": "DiffSinger",
    "language": {
      "zh": "日文",
      "en": "Japanese",
      "ja": "日本語"
    },
    "singer": "月洛櫻",
    "phonemizer": "DIFFS JA",
    "range": "G3～D5",
    "range_midi": [55, 74],
    "release_date": "2026-12-30",
    "release_url": "https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/luoying-ja-normal-v1.1",
    "page": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/luoying/ja-normal/VOICEBANK.md",
    "terms": {
      "zh": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/luoying/ja-normal/TERMS.md",
      "en": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/luoying/ja-normal/TERMS.en.md",
      "ja": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/luoying/ja-normal/TERMS.ja.md"
    },
    "restrictions": {
      "zh": "禁止將角色立繪作為素材用於二改創作。",
      "en": "Using the character illustrations as material for modified derivative works is prohibited.",
      "ja": "キャラクターの立ち絵を素材として、改変による創作に使用することは禁止です。"
    },
    "specs": {
      "zh": [
        [
          "編碼器（層 × 寬）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic 主幹（層 × 寬）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch 主幹（層 × 寬）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音長預測",
          "注意力式（attn）",
          "duration_predictor"
        ],
        [
          "音素數",
          "42",
          "phonemes"
        ],
        [
          "合併的音素",
          "7 組",
          "merged_phoneme_groups"
        ],
        [
          "聲碼器",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "訓練移調範圍",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic 參數量",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance 參數量",
          "26.9M",
          "variance_params"
        ],
        [
          "訓練步數（Acoustic / Variance）",
          "100k / 50k",
          "training_steps"
        ],
        [
          "取樣率 / 梅爾頻帶數",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "en": [
        [
          "Encoder (layers × width)",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic backbone (layers × width)",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch backbone (layers × width)",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "Duration predictor",
          "attention (attn)",
          "duration_predictor"
        ],
        [
          "Phonemes",
          "42",
          "phonemes"
        ],
        [
          "Merged phonemes",
          "7 groups",
          "merged_phoneme_groups"
        ],
        [
          "Vocoder",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "Pitch shift range in training",
          "-5 ~ +5 semitones",
          "pitch_shift_range"
        ],
        [
          "Acoustic parameters",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance parameters",
          "26.9M",
          "variance_params"
        ],
        [
          "Training steps (acoustic / variance)",
          "100k / 50k",
          "training_steps"
        ],
        [
          "Sample rate / mel bands",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "ja": [
        [
          "エンコーダー（層数 × 幅）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音素長の予測",
          "アテンション（attn）",
          "duration_predictor"
        ],
        [
          "音素数",
          "42",
          "phonemes"
        ],
        [
          "統合した音素",
          "7 組",
          "merged_phoneme_groups"
        ],
        [
          "ボコーダー",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "学習時の移調範囲",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic パラメーター数",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance パラメーター数",
          "26.9M",
          "variance_params"
        ],
        [
          "学習ステップ数（Acoustic / Variance）",
          "100k / 50k",
          "training_steps"
        ],
        [
          "サンプリング周波数 / メルバンド数",
          "44.1 kHz / 128",
          "audio"
        ]
      ]
    },
    "usage": {
      "non_commercial": "yes",
      "platform_revenue": "yes",
      "commercial_release": "ask"
    },
    "credit": {
      "text": "Vocal：月洛櫻 SVS 聲庫（月洛櫻 v1.1 / DiffSinger）",
      "note": {
        "zh": "本作品為合成歌聲，非月洛櫻本人演唱",
        "en": "This work uses synthesized singing and is not performed by Luoying.",
        "ja": "本作品は合成音声による歌唱であり、月洛櫻本人の歌唱ではありません。"
      }
    },
    "contact": "leorlive.project@gmail.com",
    "website": "https://portaly.cc/yueluoying",
    "demo": null,
    "image": {
      "src": "voicebanks/luoying-ja-normal.png",
      "width": 2560,
      "height": 1440,
      "owner": "月洛櫻",
      "owner_en": "Luoying"
    },
    "pitch": [
      [52, 2.1],
      [53, 4.3],
      [54, 12.9],
      [55, 30.0],
      [56, 71.9],
      [57, 88.9],
      [58, 76.2],
      [59, 122.8],
      [60, 146.8],
      [61, 211.0],
      [62, 245.4],
      [63, 240.8],
      [64, 321.7],
      [65, 317.9],
      [66, 299.4],
      [67, 304.9],
      [68, 315.1],
      [69, 311.0],
      [70, 196.4],
      [71, 134.9],
      [72, 134.4],
      [73, 77.5],
      [74, 66.5],
      [75, 29.0],
      [76, 14.9],
      [77, 5.0],
      [78, 6.3],
      [79, 1.3],
      [80, 1.6]
    ]
  },
  {
    "id": "yuyue/zh-normal",
    "name": "羽月",
    "name_en": "Yuyue",
    "artist": "羽月",
    "artist_en": "Yuyue",
    "status": "public",
    "version": "v1",
    "framework": "DiffSinger",
    "language": {
      "zh": "中文",
      "en": "Chinese",
      "ja": "中国語"
    },
    "singer": "羽月",
    "phonemizer": "DIFFS ZH",
    "range": "A3～C5",
    "range_midi": [57, 72],
    "release_date": "2027-01-01",
    "release_url": "https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/yuyue-zh-normal-v1",
    "page": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/yuyue/zh-normal/VOICEBANK.md",
    "terms": {
      "zh": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/yuyue/zh-normal/TERMS.md",
      "en": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/yuyue/zh-normal/TERMS.en.md",
      "ja": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/yuyue/zh-normal/TERMS.ja.md"
    },
    "restrictions": null,
    "specs": {
      "zh": [
        [
          "編碼器（層 × 寬）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic 主幹（層 × 寬）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch 主幹（層 × 寬）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音長預測",
          "注意力式（attn）",
          "duration_predictor"
        ],
        [
          "音素數",
          "64",
          "phonemes"
        ],
        [
          "合併的音素",
          "無",
          "merged_phoneme_groups"
        ],
        [
          "聲碼器",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "訓練移調範圍",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic 參數量",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance 參數量",
          "26.9M",
          "variance_params"
        ],
        [
          "訓練步數（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "取樣率 / 梅爾頻帶數",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "en": [
        [
          "Encoder (layers × width)",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic backbone (layers × width)",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch backbone (layers × width)",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "Duration predictor",
          "attention (attn)",
          "duration_predictor"
        ],
        [
          "Phonemes",
          "64",
          "phonemes"
        ],
        [
          "Merged phonemes",
          "None",
          "merged_phoneme_groups"
        ],
        [
          "Vocoder",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "Pitch shift range in training",
          "-5 ~ +5 semitones",
          "pitch_shift_range"
        ],
        [
          "Acoustic parameters",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance parameters",
          "26.9M",
          "variance_params"
        ],
        [
          "Training steps (acoustic / variance)",
          "100k / 80k",
          "training_steps"
        ],
        [
          "Sample rate / mel bands",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "ja": [
        [
          "エンコーダー（層数 × 幅）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音素長の予測",
          "アテンション（attn）",
          "duration_predictor"
        ],
        [
          "音素数",
          "64",
          "phonemes"
        ],
        [
          "統合した音素",
          "なし",
          "merged_phoneme_groups"
        ],
        [
          "ボコーダー",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "学習時の移調範囲",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic パラメーター数",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance パラメーター数",
          "26.9M",
          "variance_params"
        ],
        [
          "学習ステップ数（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "サンプリング周波数 / メルバンド数",
          "44.1 kHz / 128",
          "audio"
        ]
      ]
    },
    "usage": {
      "non_commercial": "yes",
      "platform_revenue": "yes",
      "commercial_release": "ask"
    },
    "credit": {
      "text": "Vocal：羽月 SVS 聲庫（羽月 v1.1 / DiffSinger）",
      "note": {
        "zh": "本作品為合成歌聲，非羽月本人演唱",
        "en": "This work uses synthesized singing and is not performed by Yuyue.",
        "ja": "本作品は合成音声による歌唱であり、羽月本人の歌唱ではありません。"
      }
    },
    "contact": "yuyue0244@zerorealm.tw",
    "website": "https://lit.link/zh-tw/yuyue1105",
    "demo": {
      "src": "demos/yuyue-zh-normal.mp3?v=44399192e4c355d0",
      "title": {
        "zh": "熱愛105°C的你",
        "en": "熱愛105°C的你 (Super Idol)",
        "ja": "熱愛105°Cの君"
      },
      "credit": {
        "zh": "詞曲：阿肆",
        "en": "Lyrics and music: A Si (阿肆)",
        "ja": "作詞・作曲：阿肆"
      }
    },
    "image": {
      "src": "voicebanks/yuyue-zh-normal.png",
      "width": 1667,
      "height": 3427,
      "owner": "羽月",
      "owner_en": "Yuyue"
    },
    "pitch": [
      [52, 3.2],
      [53, 8.3],
      [54, 21.4],
      [55, 54.3],
      [56, 97.7],
      [57, 147.6],
      [58, 132.9],
      [59, 204.3],
      [60, 234.9],
      [61, 268.8],
      [62, 244.9],
      [63, 328.7],
      [64, 331.3],
      [65, 332.0],
      [66, 282.9],
      [67, 274.4],
      [68, 312.2],
      [69, 298.1],
      [70, 160.3],
      [71, 160.0],
      [72, 119.3],
      [73, 91.7],
      [74, 56.7],
      [75, 25.6],
      [76, 6.0],
      [77, 1.4]
    ]
  },
  {
    "id": "topa/ja-normal",
    "name": "犬音多帕",
    "name_en": "Topa",
    "artist": "多帕",
    "artist_en": "Topa",
    "status": "draft",
    "version": "v3",
    "framework": "DiffSinger",
    "language": {
      "zh": "日文",
      "en": "Japanese",
      "ja": "日本語"
    },
    "singer": "犬音多帕",
    "phonemizer": "DIFFS JA",
    "range": "G3～F5",
    "range_midi": [55, 77],
    "release_date": null,
    "release_url": null,
    "page": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/topa/ja-normal/VOICEBANK.md",
    "terms": {
      "zh": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/topa/ja-normal/TERMS.md",
      "en": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/topa/ja-normal/TERMS.en.md",
      "ja": "https://github.com/Hikari-Tsai/svs-voicebank-release/blob/main/voicebanks/topa/ja-normal/TERMS.ja.md"
    },
    "restrictions": null,
    "specs": {
      "zh": [
        [
          "編碼器（層 × 寬）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic 主幹（層 × 寬）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch 主幹（層 × 寬）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音長預測",
          "注意力式（attn）",
          "duration_predictor"
        ],
        [
          "音素數",
          "42",
          "phonemes"
        ],
        [
          "合併的音素",
          "7 組",
          "merged_phoneme_groups"
        ],
        [
          "聲碼器",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "訓練移調範圍",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic 參數量",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance 參數量",
          "26.9M",
          "variance_params"
        ],
        [
          "訓練步數（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "取樣率 / 梅爾頻帶數",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "en": [
        [
          "Encoder (layers × width)",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic backbone (layers × width)",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch backbone (layers × width)",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "Duration predictor",
          "attention (attn)",
          "duration_predictor"
        ],
        [
          "Phonemes",
          "42",
          "phonemes"
        ],
        [
          "Merged phonemes",
          "7 groups",
          "merged_phoneme_groups"
        ],
        [
          "Vocoder",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "Pitch shift range in training",
          "-5 ~ +5 semitones",
          "pitch_shift_range"
        ],
        [
          "Acoustic parameters",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance parameters",
          "26.9M",
          "variance_params"
        ],
        [
          "Training steps (acoustic / variance)",
          "100k / 80k",
          "training_steps"
        ],
        [
          "Sample rate / mel bands",
          "44.1 kHz / 128",
          "audio"
        ]
      ],
      "ja": [
        [
          "エンコーダー（層数 × 幅）",
          "4 × 384",
          "encoder"
        ],
        [
          "Acoustic バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 1024",
          "acoustic_backbone"
        ],
        [
          "Pitch バックボーン（層数 × 幅）",
          "lynxnet2, 6 × 512",
          "pitch_backbone"
        ],
        [
          "音素長の予測",
          "アテンション（attn）",
          "duration_predictor"
        ],
        [
          "音素数",
          "42",
          "phonemes"
        ],
        [
          "統合した音素",
          "7 組",
          "merged_phoneme_groups"
        ],
        [
          "ボコーダー",
          "pc_nsf_hifigan 2025.02",
          "vocoder"
        ],
        [
          "学習時の移調範囲",
          "-5 ~ +5 半音",
          "pitch_shift_range"
        ],
        [
          "Acoustic パラメーター数",
          "69.1M",
          "acoustic_params"
        ],
        [
          "Variance パラメーター数",
          "26.9M",
          "variance_params"
        ],
        [
          "学習ステップ数（Acoustic / Variance）",
          "100k / 80k",
          "training_steps"
        ],
        [
          "サンプリング周波数 / メルバンド数",
          "44.1 kHz / 128",
          "audio"
        ]
      ]
    },
    "usage": {
      "non_commercial": "yes",
      "platform_revenue": "yes",
      "commercial_release": "ask"
    },
    "credit": {
      "text": "Vocal：犬音多帕 SVS 聲庫（犬音多帕 v3 / DiffSinger）",
      "note": {
        "zh": "本作品為合成歌聲，非多帕本人演唱",
        "en": "This work uses synthesized singing and is not performed by Topa.",
        "ja": "本作品は合成音声による歌唱であり、多帕本人の歌唱ではありません。"
      }
    },
    "contact": "samoyed.topa1120@gmail.com",
    "website": "https://samoyedtopa1120-cmd.github.io/topa-homepage/",
    "demo": null,
    "image": null,
    "pitch": [
      [53, 1.4],
      [54, 1.8],
      [55, 15.1],
      [56, 42.4],
      [57, 107.7],
      [58, 121.9],
      [59, 206.3],
      [60, 205.3],
      [61, 226.4],
      [62, 320.6],
      [63, 260.6],
      [64, 359.2],
      [65, 286.0],
      [66, 280.3],
      [67, 330.6],
      [68, 182.8],
      [69, 191.5],
      [70, 161.9],
      [71, 121.5],
      [72, 105.5],
      [73, 64.0],
      [74, 68.3],
      [75, 38.6],
      [76, 20.7],
      [77, 19.6],
      [78, 6.6],
      [79, 1.2]
    ]
  }
];
