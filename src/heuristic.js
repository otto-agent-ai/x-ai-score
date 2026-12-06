// 本地规则打分：不需要 API Key，也不上传内容。只看用词和句式特征，准确率有限。
const EN_PHRASES = [
  "delve", "tapestry", "it's important to note", "it is important to note", "in conclusion",
  "game-changer", "game changer", "in today's", "fast-paced", "navigate the", "unlock", "elevate",
  "seamless", "leverage", "landscape", "embark", "testament to", "a myriad of", "plethora",
  "furthermore", "moreover", "additionally", "ultimately", "here's the thing", "here's why",
  "let's dive", "dive into", "not just", "it's not about", "the real question", "key takeaways",
  "in summary", "foster", "robust", "pivotal", "crucial", "harness", "realm", "intricate",
  "great question", "absolutely!", "i hope this helps", "as an ai",
];
const ZH_PHRASES = [
  "总而言之", "综上所述", "值得注意的是", "需要注意的是", "此外", "与此同时", "不仅如此",
  "赋能", "深入探讨", "让我们", "在当今", "至关重要", "不可或缺", "首先", "其次", "最后",
  "换句话说", "本质上", "底层逻辑", "抓手", "闭环", "颗粒度", "毋庸置疑", "一方面", "另一方面",
  "希望对你有帮助", "作为一个AI", "作为一个人工智能", "真正的", "不是…而是", "而是",
];

const clamp = (n, a, b) => Math.max(a, Math.min(b, n));

const EN = { "常见 AI 套话": "Common AI phrase", "破折号用得很多": "Lots of em dashes", "分点列表，结构过于工整": "Tidy bullet-list structure", "多个破折号": "many em dashes", "列表/要点结构": "list structure", "emoji 开头的分点": "emoji bullets", "句长很均匀": "very even sentence length", "口语/网络用语": "casual slang", "未发现明显 AI 特征": "No clear AI signals" };

export function heuristicScore(text, lang = "zh") {
  const tr = (s) => (lang === "en" ? EN[s] ?? s : s);
  const t = text.trim();
  const lower = t.toLowerCase();
  const signals = [];
  const evidence = [];
  const quoteOf = (needle) => {
    const i = lower.indexOf(needle.toLowerCase());
    return i < 0 ? "" : t.slice(i, i + needle.length);
  };
  let z = -1.6; // 基线偏向“人写”，短帖默认低分

  const enHits = EN_PHRASES.filter((p) => lower.includes(p));
  const zhHits = ZH_PHRASES.filter((p) => t.includes(p.replace("…", "")));
  const phraseHits = enHits.length + zhHits.length;
  if (phraseHits) {
    z += Math.min(phraseHits, 5) * 0.55;
    signals.push((lang === "en" ? "phrases: " : "套话 ") + [...enHits, ...zhHits].slice(0, 3).join(lang === "en" ? ", " : "、"));
    for (const p of [...enHits, ...zhHits].slice(0, 3)) {
      evidence.push({ quote: quoteOf(p.replace("…", "")), why: tr("常见 AI 套话") });
    }
  }

  const emDash = (t.match(/—/g) || []).length;
  if (emDash >= 2) { z += 0.8; signals.push(tr("多个破折号")); evidence.push({ quote: "", why: tr("破折号用得很多") }); }
  else if (emDash === 1 && t.length < 400) { z += 0.35; }

  const lines = t.split(/\n+/).filter(Boolean);
  const listLines = lines.filter((l) => /^\s*([-•*▪️✅✔️👉🔹🔸➡️]|\d+[.)、]|[一二三四五六七八九十]+、)/u.test(l));
  if (listLines.length >= 3) { z += 0.9; signals.push(tr("列表/要点结构")); evidence.push({ quote: "", why: tr("分点列表，结构过于工整") }); }

  const emojiBullets = lines.filter((l) => /^\s*\p{Extended_Pictographic}/u.test(l)).length;
  if (emojiBullets >= 3) { z += 0.6; signals.push(tr("emoji 开头的分点")); }

  // 句长是否过于均匀
  const sentences = t.split(/(?<=[.!?。！？])\s*/).map((s) => s.trim()).filter((s) => s.length > 3);
  if (sentences.length >= 4) {
    const lens = sentences.map((s) => s.length);
    const mean = lens.reduce((a, b) => a + b, 0) / lens.length;
    const sd = Math.sqrt(lens.reduce((a, b) => a + (b - mean) ** 2, 0) / lens.length);
    if (sd / mean < 0.35) { z += 0.6; signals.push(tr("句长很均匀")); }
  }

  // 人类随意写作的特征
  const casual = /\b(lol|lmao|tbh|imo|idk|ngl|smh|wtf|omg)\b|哈哈|233|笑死|卧槽|草|绷不住|xswl|yyds/i.test(t);
  if (casual) { z -= 0.9; signals.push(tr("口语/网络用语")); }
  if (/(.)\1{3,}/u.test(t)) { z -= 0.4; } // 叠字、啊啊啊啊
  if (/^[a-z]/.test(t) && /[a-z]/.test(t)) { z -= 0.3; } // 英文小写开头
  if (t.length < 60) z -= 0.6;
  if (t.length > 280) z += 0.3;

  const score = Math.round(100 / (1 + Math.exp(-z)));
  return {
    score: clamp(score, 1, 99),
    reason: signals.length ? signals.slice(0, 3).join(lang === "en" ? "; " : "；") : tr("未发现明显 AI 特征"),
    evidence: score >= 40 ? evidence.slice(0, 4) : [],
  };
}
