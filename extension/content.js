(() => {
  // 插件更新或重新加载后会给已打开的页面重新注入脚本：先清掉上一份脚本留下的界面
  document.querySelectorAll("#xai-root, .xai-chip, .xai-pchip").forEach((n) => n.remove());
  // 同一个页面里只留最新注入的一份脚本：插件被重新加载，或者有更新的一份注入进来，旧的就停工
  const INST = String(Date.now()) + Math.random();
  document.documentElement.dataset.xaiInst = INST;
  const alive = () => !!chrome.runtime?.id && document.documentElement.dataset.xaiInst === INST;

  // ================= 文案（中 / 英，跟随浏览器语言） =================
  const LANG = /^zh/i.test(navigator.language || "") ? "zh" : "en";
  const T = {
    zh: {
      app: "AI 浓度检测", score: "AI 浓度", local: "本地",
      kind: { post: "这条帖子的 AI 浓度", reply: "这条评论的 AI 浓度", quote: "这条引用的 AI 浓度", article: "这篇文章的 AI 浓度" },
      verdict: ["像人写的", "偏人写", "说不准", "偏 AI", "很可能是 AI 写的"],
      human: "像人写的", ai: "像 AI 写的",
      tip: "检测这页的 AI 浓度", tipStop: "点击停止检测", settings: "设置", results: "检测结果", resEmpty: "这页还没检测", resEmptyP: "检测完，这里会显示这页的浓度分布和浓度最高的几条。", close: "关闭", recheck: "重新检测这条",
      first: "先选一个检测方式", firstP: "用你自己的大模型 API Key 判断最准；也可以先用本地规则，免费，但没那么准。",
      chooseProv: "选择服务商", next: "下一步", tryLocal: "先用本地规则试试", back: "返回",
      tabLlm: "大模型", tabLocal: "本地规则", localTag: "免费 · 不上传", provider: "检测方式", apiKey: "API Key", getKey: "去获取 Key ↗",
      keyPh: "粘贴你的 API Key", model: "模型", modelName: "模型名", modelPh: "比如 qwen-plus", baseUrl: "接口地址（Base URL）",
      modelsAfter: "填好 Key 后自动读取模型列表", customHint: "支持任何兼容 OpenAI 接口的服务，包括本机的 Ollama、LM Studio。",
      safe: "Key 只存在这台电脑的浏览器里，检测时帖子文字会发给你选的服务商",
      localCard: "本地规则只看用词和句式，免费，不会上传内容，但没那么准，也没有逐句依据。",
      hl: "在原文里画出可疑句子", fold: "折叠浓度 80 以上的内容", auto: "打开 X 时自动检测",
      saveVerify: "保存并验证", verifying: "正在验证…", verifyAgain: "重新验证", startPage: "开始检测这页", rescanPage: "重新检测这页",
      connected: (n) => (n ? `已连接，读取到 ${n} 个可用模型` : "已连接"),
      stats: (n) => `累计 ${n} 条`, clear: "清空缓存", cleared: "缓存已清空",
      running: "正在检测这页", runningN: (a, b) => `正在检测这页 · ${a} / ${b} 条`, stop: "停止",
      done: "这页检测完了", doneSub: (n, avg, hi) => `${n} 条，平均浓度 ${avg}${hi ? `，${hi} 条在 80 以上` : ""}`, rescan: "重新检测",
      waiting: "等你滚动到更多内容", dist: "这页的浓度分布", scored: (n) => `已出分 ${n} 条`, top: "浓度最高的", jump: "点一下跳到帖子", change: "修改",
      failBar: { auth: "Key 失效，已改用本地规则", credit: "余额不足，已改用本地规则", other: "大模型请求失败，已改用本地规则" },
      failSub: "后面的内容用本地规则判断，标签上会写「本地」", fix: "去修复",
      err: {
        auth: "Key 无效或已过期（401）。检查是不是多复制了空格，或者去服务商后台重新生成一个。",
        credit: (s) => `余额不足${s ? `（${s}）` : ""}。充值后点「重新验证」，再重新检测这页。`,
        rate: "请求太频繁或额度用完了（429），过一会儿再试。",
        model: "模型不存在（404），换一个模型试试。",
        network: "连不上服务商。检查网络，或者接口地址是不是写对了。",
        timeout: "模型响应太慢，超过 40 秒的那几条先用本地规则估算了。可以换一个更快的模型。",
        base: "接口地址要以 https:// 或 http:// 开头。",
        perm: (o) => `需要先允许插件访问 ${o}。`, permBtn: "去授权",
        refusal: "服务商拒绝处理这批内容。",
        server: "服务商那边出错了，稍后再试。",
        parse: "模型返回的格式不对，换个模型试试。",
        api: (m) => `请求失败${m ? `：${m}` : ""}`,
      },
      judged: (m) => `由 ${m} 判断，仅供参考`, judgedLocal: "本地规则判断，仅供参考",
      localNote: "本地规则只看用词和句式，没有逐句依据，仅供参考。", useLlm: "用大模型再判断这条",
      checking: "正在判断这条…", short: "内容太短，没法判断", shortP: "很短的帖子、只有表情或只有链接的帖子不打分，不调用模型，也不花钱。",
      stale: "插件刚更新过，请刷新这个页面再检测",
      hol: "节日装饰", snow: "页面飘雪", gLim: "圣诞限定", gTitle: "如果 TA 来写圣诞祝福", gTitleMe: "如果我来写圣诞祝福",
      gP: "用 TA 最近发帖的口吻写一句圣诞祝福，看看像不像。", gPMe: "用你最近发帖的口吻写一句圣诞祝福，可以直接拿去发。", gGo: "写一条", gWait: "正在模仿 TA 的口吻…", gWaitMe: "正在模仿你的口吻…",
      gAi: "AI 模仿", gAiThem: "不是 TA 本人写的", gAiMe: "按你最近的帖子写的", gCopy: "复制", gShare: "分享祝福图", gAgain: "换一条", gPost: "拿去发帖", gCopied: "已复制",
      gNeedLlm: "这张卡需要大模型来写。配置好大模型后可用。", gSetup: "去配置", gErr: "没写出来，再试一次。", gFew: "TA 带文字的帖子太少，学不出口吻。",
      gNote: (h) => `（AI 模仿 @${h} 的口吻，不是本人写的）`, gShareK: (h) => `我让 AI 模仿了 @${h}`, gShareKMe: "我让 AI 模仿了我自己", gShareT: "如果 TA 来写\n圣诞祝福", gShareTMe: "如果我来写\n圣诞祝福",
      gShareAi: (h) => `AI 模仿 @${h} 的口吻生成，不是本人写的`, gShareAiMe: "AI 模仿我的口吻生成，不是我本人写的", gStamp: "圣诞限定",
      noPosts: "没在这页找到帖子。到设置里点「复制诊断信息」发给我们", diag: "复制诊断信息", diagOk: "诊断信息已复制，直接粘贴发给我们就行（不含帖子内容和 Key）", prov: "本地 · 模型判断中",
      failed: "这条没判断出来", failedP: "请求超时了，也可能是服务商拒绝处理这条内容。", retry: "重试", useLocal: "用本地规则",
      pageOff: "这个页面不打分", pageOffP: "通知、私信、设置这类页面不检测。到首页、帖子详情、个人主页或搜索结果里再试。",
      pName: "成分报告", pEntry: "测测 TA 的成分", pReading: "正在读 TA 最近的帖子…", pReadingN: (n) => `正在读 TA 最近 ${n} 条帖子…`,
      pFew: "帖子太少，测不准", pFewP: "已经自动往下翻了几屏，TA 自己写的帖子还是不到 5 条（转帖不算）。", pRetry: "再试一次",
      pErr: "这次没测出来", pErrP: "请求失败了，可以再试一次。",
      pNear: (n) => `根据最近 ${n} 条帖子`, pAvg: "AI 浓度均值", pTags: "特征", pRoast: "点评", pLabel: "配料表", pLabelNote: (n) => `按最近 ${n} 条帖子估算`,
      pShare: "生成分享图", shPick: "分享哪几张？", shSaveN: (n) => `保存 ${n} 张图`, shSavedN: (n) => `已保存 ${n} 张图`, shNone: "先选一张", shRep: "成分报告", shRepD: "称号、分数、特征、成分表", shGreet: "圣诞祝福", shGreetD: "TA 口吻的祝福，带「AI 模仿」说明", shGreetOff: "还没写祝福，先在祝福卡里点「写一条」", shSaveRep: "保存成分报告图", shSaveGreet: "保存圣诞祝福图", gAuto: "自动", gAutoD: "TA 主要用中文就写中文，否则写英文", gLangNote: "换语言会重新写一条", gLangAria: "祝福语言", gWhy: "为什么这像 TA", gWhyMe: "为什么这像你", gTry: "在任何人的主页都能生成一条", pAgain: "重新测", pBy: (m) => `由 ${m} 判断 · 仅供娱乐`, pByLocal: "本地规则估算 · 仅供娱乐",
      pSaved: "分享图已下载", pSavedCopied: "分享图已复制，也下载到了本地", pShareWho: (h) => `我测了 @${h} 的成分`, pShareTail: "测测你关注的人",
      titles: [["纯血活人", "错别字、口癖、情绪都是真的。", "打字像说话，AI 学不来。"], ["偶尔借个脑", "大部分自己写，偶尔让 AI 润个色。", "正文是本人，结尾那句金句可能借来的。"], ["人机合体", "一半自己一半 AI，赛博半人马。", "上一条在吐槽外卖，下一条在讲「三个底层认知」。"], ["AI 代言人", "多数是 AI 写的，偶尔露出真人。", "发帖很勤，回复区却很少出现本人。"], ["伪人", "几乎没有人类痕迹。", "每条推都像产品发布会。"]],
      tags: { hype: "营销号复读机", jargon: "黑话十级", yesman: "捧哏机器人", gm: "GM 打卡机", translator: "翻译腔搬运工", unhinged: "发疯文学家", support: "AI 客服脸", oneword: "一字回复侠", meme: "梗图搬运工", online: "高强度冲浪", plug: "自家带货王", caps: "全大写播音员", exclaim: "感叹号批发商", superl: "史上最强体", essay: "小作文作家", caveat: "免责声明达人", lurker: "深海潜水员", vague: "谜语人", doom: "末日预言家", chart: "甩图不解释", shill: "喊单带货王", hook: "钩子大师", soup: "鸡汤熬制师", farm: "互动乞讨者", humble: "凡尔赛选手" },
      folded: "已折叠 · 点我展开", fx: "Alt Shift A", needPage: "",
    },
    en: {
      app: "AI Score", score: "AI score", local: "Local",
      kind: { post: "AI score for this post", reply: "AI score for this reply", quote: "AI score for this quote", article: "AI score for this article" },
      verdict: ["Human-like", "Leans human", "Unclear", "Leans AI", "Likely written by AI"],
      human: "Human-like", ai: "AI-like",
      tip: "Scan this page for AI", tipStop: "Click to stop scanning", settings: "Settings", results: "Results", resEmpty: "Not scanned yet", resEmptyP: "After a scan, this shows the page's score distribution and top-scoring posts.", close: "Close", recheck: "Re-check this post",
      first: "Choose how to detect", firstP: "Your own AI model API key gives the best results. Local rules are free but less accurate.",
      chooseProv: "Choose a provider", next: "Next", tryLocal: "Try local rules first", back: "Back",
      tabLlm: "AI model", tabLocal: "Local rules", localTag: "Free · offline", provider: "Scored by", apiKey: "API key", getKey: "Get a key ↗",
      keyPh: "Paste your API key", model: "Model", modelName: "Model name", modelPh: "e.g. qwen-plus", baseUrl: "Endpoint (Base URL)",
      modelsAfter: "Models load after you add a key", customHint: "Works with any OpenAI-compatible API, including local Ollama and LM Studio.",
      safe: "Your key stays in this browser. Post text is sent to the provider you choose.",
      localCard: "Local rules only look at wording and structure. Free and nothing is uploaded, but less accurate and without evidence quotes.",
      hl: "Underline suspicious phrases", fold: "Collapse posts scoring 80+", auto: "Auto-scan when X opens",
      saveVerify: "Save and verify", verifying: "Verifying…", verifyAgain: "Verify again", startPage: "Scan this page", rescanPage: "Rescan this page",
      connected: (n) => (n ? `Connected, found ${n} models` : "Connected"),
      stats: (n) => `${n} checked`, clear: "Clear cache", cleared: "Cache cleared",
      running: "Scanning this page", runningN: (a, b) => `Scanning this page · ${a} / ${b}`, stop: "Stop",
      done: "This page is done", doneSub: (n, avg, hi) => `${n} posts, average ${avg}${hi ? `, ${hi} above 80` : ""}`, rescan: "Rescan",
      waiting: "Scroll to load more posts", dist: "Score distribution on this page", scored: (n) => `${n} scored`, top: "Highest scores", jump: "Click to jump to post", change: "Change",
      failBar: { auth: "Key failed, switched to local rules", credit: "Out of credit, switched to local rules", other: "AI model failed, switched to local rules" },
      failSub: 'The rest use local rules and are tagged "Local"', fix: "Fix it",
      err: {
        auth: "Key invalid or expired (401). Check for extra spaces, or create a new one in your provider's dashboard.",
        credit: (s) => `Out of credit${s ? ` (${s})` : ""}. Top up, verify again, then rescan this page.`,
        rate: "Too many requests or quota used up (429). Try again later.",
        model: "Model not found (404). Try another model.",
        network: "Can't reach the provider. Check your network or the endpoint.",
        timeout: "The model took over 40s, so those posts used local rules. Try a faster model.",
        base: "The endpoint must start with https:// or http://.",
        perm: (o) => `Allow the extension to access ${o} first.`, permBtn: "Allow",
        refusal: "The provider declined this content.",
        server: "The provider had an error. Try again later.",
        parse: "The model returned an unexpected format. Try another model.",
        api: (m) => `Request failed${m ? `: ${m}` : ""}`,
      },
      judged: (m) => `Judged by ${m} · for reference only`, judgedLocal: "Judged by local rules · for reference only",
      localNote: "Local rules only look at wording and structure. No evidence quotes; for reference only.", useLlm: "Re-check with AI model",
      checking: "Checking this post…", short: "Too short to judge", shortP: "Very short posts, or posts with only emoji or links, aren't scored. No model call, no cost.",
      stale: "The extension was updated. Refresh this page, then try again.",
      hol: "Holiday decorations", snow: "Snow on the page", gLim: "Holiday edition", gTitle: "If they wrote a Christmas greeting", gTitleMe: "If I wrote a Christmas greeting",
      gP: "A Christmas greeting in the voice of their recent posts. See how close it gets.", gPMe: "A Christmas greeting in the voice of your recent posts. Post it if you like it.", gGo: "Write one", gWait: "Getting their voice right…", gWaitMe: "Getting your voice right…",
      gAi: "AI imitation", gAiThem: "Not written by them", gAiMe: "Based on your recent posts", gCopy: "Copy", gShare: "Share greeting", gAgain: "Another", gPost: "Use in a post", gCopied: "Copied",
      gNeedLlm: "This card needs an AI model to write. Set one up to use it.", gSetup: "Set up", gErr: "Couldn't write one. Try again.", gFew: "Too few text posts to learn their voice.",
      gNote: (h) => `(AI imitation of @${h}'s voice. Not written by them.)`, gShareK: (h) => `I asked AI to imitate @${h}`, gShareKMe: "I asked AI to imitate me", gShareT: "If they wrote a\nChristmas greeting", gShareTMe: "If I wrote a\nChristmas greeting",
      gShareAi: (h) => `AI imitation of @${h}'s voice. Not written by them.`, gShareAiMe: "AI imitation of my voice. Not written by me.", gStamp: "HOLIDAY EDITION",
      noPosts: "No posts found on this page. Open settings and tap “Copy diagnostics”.", diag: "Copy diagnostics", diagOk: "Diagnostics copied. Paste it to us (no post text, no key).", prov: "local · model checking",
      failed: "Couldn't score this one", failedP: "The request timed out, or the provider declined this content.", retry: "Retry", useLocal: "Use local rules",
      pageOff: "This page isn't scored", pageOffP: "Notifications, messages and settings aren't scanned. Try the home timeline, a post, a profile or search results.",
      pName: "Ingredient report", pEntry: "Test their ingredients", pReading: "Reading their recent posts…", pReadingN: (n) => `Reading their last ${n} posts…`,
      pFew: "Too few posts to tell", pFewP: "Scrolled a few screens and still found fewer than 5 posts of their own (reposts don't count).", pRetry: "Try again",
      pErr: "Couldn't test this time", pErrP: "The request failed. Try again.",
      pNear: (n) => `Based on last ${n} posts`, pAvg: "Avg AI score", pTags: "Traits", pRoast: "Verdict", pLabel: "Ingredients", pLabelNote: (n) => `Estimated from last ${n} posts`,
      pShare: "Make share image", shPick: "Which ones?", shSaveN: (n) => `Save ${n} images`, shSavedN: (n) => `Saved ${n} images`, shNone: "Pick at least one", shRep: "Ingredient report", shRepD: "Title, score, traits, ingredients", shGreet: "Christmas greeting", shGreetD: "Greeting in their voice, with the “AI imitation” note", shGreetOff: "No greeting yet. Tap “Write one” in the card first", shSaveRep: "Save report image", shSaveGreet: "Save greeting image", gAuto: "Auto", gAutoD: "Chinese if they mostly post in Chinese, otherwise English", gLangNote: "Switching writes a new greeting", gLangAria: "Greeting language", gWhy: "Why this sounds like them", gWhyMe: "Why this sounds like you", gTry: "Try it on any profile", pAgain: "Re-test", pBy: (m) => `Judged by ${m} · just for fun`, pByLocal: "Local rules estimate · just for fun",
      pSaved: "Share image downloaded", pSavedCopied: "Share image copied and downloaded", pShareWho: (h) => `I tested @${h}`, pShareTail: "Test the people you follow",
      titles: [["Certified Human", "Typos, tics and real feelings.", "Types like they talk. No AI writes like that."], ["Mostly Human", "Writes their own, lets AI polish now and then.", "The post is theirs. That last punchy line might be borrowed."], ["Cyborg", "Half them, half AI.", "One post rants about takeout, the next lists \"3 mental models\"."], ["Ghostwritten", "Mostly AI, with the odd human moment.", "Posts a lot, but rarely shows up in their own replies."], ["Replicant", "Barely a trace of a human.", "Every post reads like a product launch."]],
      tags: { hype: "LinkedIn Brain", jargon: "Buzzword Bingo", yesman: "Reply Guy", gm: "GM Farmer", translator: "Copypasta Chef", unhinged: "Certified Unhinged", support: "HR-Approved", oneword: "One-Word Wonder", meme: "Meme Dealer", online: "Chronically Online", plug: "Shameless Plugger", caps: "CAPS LOCK ENJOYER", exclaim: "Exclamation Hoarder", superl: "Superlative Addict", essay: "Wall-of-Text Architect", caveat: "Caveat Collector", lurker: "Professional Lurker", vague: "Vagueposter", doom: "Doomposter", chart: "Chart, No Context", shill: "Bag Pumper", hook: "Threadboi", soup: "Fortune Cookie", farm: "Engagement Farmer", humble: "Humblebragger" },
      folded: "Collapsed · click to show", fx: "Alt Shift A",
    },
  }[LANG];

  // ================= 服务商 =================
  const PROVIDERS = [
    { id: "anthropic", name: "Claude", org: "Anthropic", keyUrl: "https://console.anthropic.com/settings/keys", defaultModel: "claude-opus-5-5" },
    { id: "openai", name: "OpenAI", org: "OpenAI", keyUrl: "https://platform.openai.com/api-keys" },
    { id: "gemini", name: "Gemini", org: "Google", keyUrl: "https://aistudio.google.com/apikey" },
    { id: "deepseek", name: "DeepSeek", org: "DeepSeek", keyUrl: "https://platform.deepseek.com/api_keys", defaultModel: "deepseek-chat" },
    { id: "qwen", name: LANG === "zh" ? "通义千问" : "Qwen", org: LANG === "zh" ? "阿里云" : "Alibaba Cloud", keyUrl: "https://bailian.console.aliyun.com/?apiKey=1" },
    { id: "kimi", name: "Kimi", org: LANG === "zh" ? "月之暗面" : "Moonshot AI", keyUrl: "https://platform.moonshot.cn/console/api-keys" },
    { id: "zhipu", name: LANG === "zh" ? "智谱 GLM" : "Zhipu GLM", org: LANG === "zh" ? "智谱" : "Zhipu AI", keyUrl: "https://open.bigmodel.cn/usercenter/apikeys" },
    { id: "openrouter", name: "OpenRouter", org: "OpenRouter", keyUrl: "https://openrouter.ai/keys" },
    { id: "custom", name: LANG === "zh" ? "自定义" : "Custom", org: LANG === "zh" ? "OpenAI 兼容" : "OpenAI-compatible" },
  ];
  const PROV = Object.fromEntries(PROVIDERS.map((p) => [p.id, p]));
  const LOGOS = globalThis.XAI_LOGOS ?? {};
  const MODEL_TAG = (id) =>
    /opus/.test(id) ? (LANG === "zh" ? "最准" : "Most accurate") : /sonnet/.test(id) ? (LANG === "zh" ? "约一半价" : "About half price") : /haiku/.test(id) ? (LANG === "zh" ? "最便宜" : "Cheapest") : "";

  // ================= 设置 =================
  const DEFAULTS = {
    setupDone: false, backend: "llm", provider: "anthropic", keys: {}, models: {}, modelLists: {}, verified: {},
    baseUrl: "", customModel: "", showHighlights: true, foldHigh: false, autoStart: false, dockY: 0.55, stats: { analyzed: 0 }, holiday: true, snow: true,
  };
  // 圣诞限定：12 月 1 日到 1 月 1 日
  const inSeason = () => {
    const d = new Date();
    return d.getMonth() === 11 || (d.getMonth() === 0 && d.getDate() === 1);
  };
  const festive = () => S.holiday !== false && inSeason();
  // 当前登录的账号（用来判断是不是在看自己的主页）
  function myHandle() {
    const a = document.querySelector('a[data-testid="AppTabBar_Profile_Link"]') ?? [...document.querySelectorAll("nav a[href]")].find((x) => {
      const m = x.getAttribute("href").match(/^\/([A-Za-z0-9_]{1,15})$/);
      return m && !RESERVED.has(m[1].toLowerCase());
    });
    return a?.getAttribute("href").slice(1).toLowerCase() ?? null;
  }
  const greets = new Map(); // handle -> { status: wait | done | err, text, code }
  let S = { ...DEFAULTS };
  const save = (o) => chrome.storage.local.set(o);
  const curModel = () => (S.provider === "custom" ? S.customModel : S.models[S.provider] || PROV[S.provider]?.defaultModel || "");
  const llmReady = () => S.backend === "llm" && !!S.verified[S.provider] && !!curModel();

  // ================= 检测状态 =================
  const MIN_CHARS = 30;
  const TEXT_SEL = '[data-testid="tweetText"], [data-testid="twitterArticleRichTextView"], [data-testid="longformRichTextComponent"]';
  // 只在有帖子可看的页面打分：首页、搜索、探索、帖子详情、个人主页、列表、书签、社区。通知、私信、设置等页面不打分。
  const RESERVED = new Set(["home", "explore", "search", "hashtag", "notifications", "messages", "i", "settings", "compose", "login", "logout", "signup", "tos", "privacy", "jobs", "premium", "verified-choose", "account", "intent", "share", "chat", "grok", "jf", "lists", "bookmarks", "communities", "who_to_follow", "connect_people"]);
  const USER_TABS = new Set(["with_replies", "media", "likes", "highlights", "articles", "superfollows"]);
  const PROFILE_TABS = new Set(["with_replies", "media", "highlights", "articles"]);
  const EXCLUDE_SEL = '[data-testid="DMDrawer"], [data-testid^="DmActivity"], [data-testid="dm-conversation-panel"], [data-testid="sidebarColumn"], [data-testid="notification"]';
  // 默认都打分，只排除明确不该打分的页面：通知、私信、设置、Grok、登录等。
  // （v0.4.0 用的是「只允许名单内页面」，名单漏掉的页面会整页不出结果，所以改成排除法。）
  const BLOCKED = new Set(["notifications", "messages", "settings", "chat", "grok", "login", "logout", "signup", "account", "jobs", "tos", "privacy"]);
  const BLOCKED_I = new Set(["chat", "grok", "flow", "premium_sign_up", "verified-choose", "monetization", "connect_people"]);
  function pageAllowed(path = location.pathname) {
    const [a = "", b = ""] = path.split("/").filter(Boolean).map((x) => x.toLowerCase());
    if (a === "i") return !BLOCKED_I.has(b);
    return !BLOCKED.has(a);
  }
  function profileHandle(path = location.pathname) {
    const seg = path.split("/").filter(Boolean);
    if (!seg.length || RESERVED.has(seg[0].toLowerCase()) || !/^[A-Za-z0-9_]{1,15}$/.test(seg[0])) return null;
    return seg.length === 1 || PROFILE_TABS.has(seg[1].toLowerCase()) ? seg[0] : null;
  }
  // ---------- 找帖子、找正文 ----------
  // 先用 X 的固定标记找；找不到（X 改版）就退到按页面结构猜：article 标签、时间戳所在的列表项、带 lang 的正文块。
  const TEXT_ALL = TEXT_SEL + ", [data-xai-text]";
  const POST_ANY = 'article[data-testid="tweet"], article, [role="article"], [data-xai-post]';
  let domMode = "std"; // std：固定标记可用；后面是退到了哪一层
  const outer = (list) => list.filter((e) => !list.some((o) => o !== e && o.contains(e)));
  const markPosts = (list) => (list.forEach((e) => (e.dataset.xaiPost = "1")), list);
  function postRoots(scope = document) {
    let r = [...scope.querySelectorAll('article[data-testid="tweet"]')];
    if (r.length) return (domMode = "std"), r;
    r = [...scope.querySelectorAll('article, [role="article"]')];
    if (r.length) return (domMode = "article"), r.filter((e) => !e.parentElement?.closest('article, [role="article"]'));
    r = [...scope.querySelectorAll('[data-testid="cellInnerDiv"]')].filter((c) => c.querySelector("time[datetime]"));
    if (r.length) return (domMode = "cell"), markPosts(r);
    const times = [...scope.querySelectorAll("time[datetime]")];
    if (!times.length) return (domMode = "none"), [];
    // 时间线是一个列表，每条帖子是列表的一个子元素：找「直接子元素里带时间戳最多」的那个容器
    const kids = new Map();
    for (const t of times)
      for (let c = t, n = t.parentElement; n && n !== document.documentElement; c = n, n = n.parentElement) {
        let set = kids.get(n);
        if (!set) kids.set(n, (set = new Set()));
        set.add(c);
        if (n === scope) break;
      }
    let best = null, bn = 1;
    for (const [n, set] of kids) if (set.size > bn || (set.size === bn && best && n.contains(best))) (best = n), (bn = set.size);
    domMode = "struct";
    if (best) return markPosts([...kids.get(best)]);
    let n = times[0];
    while (n.parentElement && n.parentElement !== scope && n.parentElement !== document.body && (n.offsetHeight < 60 || n.innerText.length < 40)) n = n.parentElement;
    return markPosts([n]);
  }
  // 帖子正文：不算翻译插件（沉浸式翻译等）插进去的译文
  const TR_SEL = '.immersive-translate-target-wrapper, [data-immersive-translate-translation-element-mark]';
  function textOf(el) {
    if (!el.querySelector(TR_SEL)) return el.innerText.trim();
    let out = "";
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, { acceptNode: (n) => (n.nodeType === 1 && n.matches(TR_SEL) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
    for (let n; (n = w.nextNode()); ) out += n.nodeType === 3 ? n.data : n.tagName === "BR" ? "\n" : "";
    return out.trim();
  }
  // x 是不是在帖子 a 引用的那条帖子里（旧版：嵌套的 role=link；新版：嵌套的 article）
  function inQuoteOf(a, x) {
    const q = x.closest('div[role="link"]');
    if (q && a.contains(q) && q !== a) return true;
    const ar = x.closest('article, [role="article"]');
    return !!(ar && ar !== a && a.contains(ar));
  }
  // 发帖时间：有 time 标签就用；新版 X 没有，就从帖子链接里的编号算出来
  function timeOf(a) {
    const t = a.querySelector("time[datetime]")?.getAttribute("datetime");
    if (t) return t;
    const id = [...a.querySelectorAll('a[href*="/status/"]')].find((l) => !inQuoteOf(a, l))?.getAttribute("href").match(/\/status\/(\d{8,})/)?.[1];
    try {
      return id ? new Date(Number(BigInt(id) >> 22n) + 1288834974657).toISOString() : null;
    } catch {
      return null;
    }
  }
  const SKIP_IN = 'a, button, time, [role="button"], .xai-chip, [data-testid="User-Name"], [data-testid="socialContext"]';
  function textEls(post) {
    let r = [...post.querySelectorAll(TEXT_SEL)];
    if (r.length) return r;
    r = [...post.querySelectorAll("[data-xai-text]")].filter((e) => e.innerText.trim());
    if (r.length) return r;
    r = outer([...post.querySelectorAll("div[lang], span[lang], p[lang]")].filter((e) => !e.closest(SKIP_IN) && !e.closest(TR_SEL) && e.innerText.trim()));
    if (!r.length) {
      // 连 lang 都没有：取帖子里最长的那一两段文字
      const c = outer([...post.querySelectorAll("div[dir], span[dir], p")].filter((e) => !e.closest(SKIP_IN) && !e.querySelector('time, button, [role="button"], img, video')))
        .map((e) => [e, visibleLen(e.innerText)])
        .filter((x) => x[1] >= 8)
        .sort((a, b) => b[1] - a[1]);
      r = c.filter((x, i) => i === 0 || x[1] >= MIN_CHARS).slice(0, 2).map((x) => x[0]);
    }
    r.forEach((e) => (e.dataset.xaiText = "1"));
    return r;
  }
  // 固定标记找不到正文时，按结构把正文块标出来
  function deepMark() {
    if (document.querySelector(TEXT_SEL)) return;
    for (const p of postRoots(primaryCol())) if (!p.closest(EXCLUDE_SEL)) textEls(p);
  }
  const localScore = (text) => {
    try {
      return typeof XAI_HEUR === "function" ? XAI_HEUR(text, LANG) : null;
    } catch {
      return null;
    }
  };

  let active = false;
  let startedAt = 0, lastSend = null;
  let seq = 0;
  let runErr = null; // 本轮检测中的大模型错误（已回退本地规则）
  const state = new WeakMap(); // 文本元素 -> { id, text, kind, short }
  const byId = new Map(); // id -> 文本元素
  const results = new Map(); // id -> 结果
  const pending = new Set(); // 等待结果的 id
  const queue = new Map();
  let flushTimer = null;
  let inflight = 0;

  const lvOf = (s) => Math.min(4, Math.floor(s / 20));
  const visibleLen = (t) => {
    const s = t.replace(/https?:\/\/\S+/g, "").replace(/[\s\p{Extended_Pictographic}\p{P}\p{S}]/gu, "");
    return s.length + (s.match(/[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]/g) ?? []).length; // 中日韩文字一个算两个
  };

  // ---------- 划线（CSS Custom Highlight，不改动 X 的 DOM） ----------
  const canHL = typeof Highlight !== "undefined" && CSS.highlights;
  const hl4 = canHL ? new Highlight() : null;
  const hl3 = canHL ? new Highlight() : null;
  const hlF = canHL ? new Highlight() : null;
  if (canHL) {
    CSS.highlights.set("xai-l4", hl4);
    CSS.highlights.set("xai-l3", hl3);
    CSS.highlights.set("xai-focus", hlF);
  }
  const rangesById = new Map();

  function rangeFor(el, quote) {
    const q = quote.trim();
    if (q.length < 2) return null;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const nodes = [];
    let full = "";
    for (let n; (n = walker.nextNode()); ) {
      nodes.push([n, full.length]);
      full += n.data;
    }
    let i = full.indexOf(q);
    if (i < 0) i = full.toLowerCase().indexOf(q.toLowerCase());
    if (i < 0) return null;
    const at = (pos, end) => {
      for (let k = nodes.length - 1; k >= 0; k--) {
        const [n, off] = nodes[k];
        if (pos > off || (pos === off && !end)) return [n, pos - off];
      }
      return [nodes[0][0], 0];
    };
    const r = document.createRange();
    try {
      r.setStart(...at(i, false));
      r.setEnd(...at(i + q.length, true));
    } catch {
      return null;
    }
    return r;
  }

  function paintHighlights(id) {
    if (!canHL) return;
    for (const r of rangesById.get(id) ?? []) {
      hl4.delete(r);
      hl3.delete(r);
    }
    rangesById.delete(id);
    const el = byId.get(id);
    const r = results.get(id);
    if (!el || !r || r.score == null) return;
    const list = [];
    for (const ev of r.evidence ?? []) {
      ev._range = ev.quote ? rangeFor(el, ev.quote) : null;
      if (ev._range && S.showHighlights && r.score >= 40) {
        (r.score >= 80 ? hl4 : hl3).add(ev._range);
        list.push(ev._range);
      }
    }
    rangesById.set(id, list);
  }

  // ---------- 内容类型 ----------
  function kindOf(el) {
    if (el.matches('[data-testid="twitterArticleRichTextView"], [data-testid="longformRichTextComponent"]')) return "article";
    const article = el.closest(POST_ANY);
    if (!article) return "post";
    const link = el.closest('div[role="link"]');
    if (link && article.contains(link) && link !== article) return "quote";
    if (article.parentElement?.closest(POST_ANY)) return "quote";
    const sid = location.pathname.match(/\/status\/(\d+)/)?.[1];
    if (sid) {
      const isFocal = (a) => !!a.querySelector(`a[href*="/status/${sid}"] time`) || [...a.querySelectorAll(`a[href*="/status/${sid}"]`)].some((l) => !inQuoteOf(a, l));
      if (isFocal(article)) return "post";
      const focal = postRoots().find(isFocal);
      if (focal && focal.compareDocumentPosition(article) & Node.DOCUMENT_POSITION_FOLLOWING) return "reply";
      return "post";
    }
    if (/^(Replying to|回复|回覆)\s*@/m.test(article.innerText)) return "reply";
    return "post";
  }

  // ---------- 帖子上的浓度标签 ----------
  function chipFor(el) {
    const next = el.nextElementSibling;
    if (next?.classList.contains("xai-chip")) return next;
    const b = document.createElement("button");
    b.type = "button";
    b.className = "xai-chip";
    b.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      const info = state.get(el);
      if (!info) return;
      if (el.dataset.xaiFold === "1") {
        el.dataset.xaiFold = "0";
        render(info.id);
        return;
      }
      ui.openNote(info.id, b);
    });
    el.insertAdjacentElement("afterend", b);
    return b;
  }

  function setChip(b, lv, num, extra, label) {
    b.dataset.lv = lv;
    b.innerHTML = `<i class="xai-dot" aria-hidden="true"></i>${esc(T.score)} <b>${esc(num)}</b>${extra ? `<em>${esc(extra)}</em>` : ""}`;
    b.setAttribute("aria-label", label);
  }

  function render(id) {
    const el = byId.get(id);
    const info = el && state.get(el);
    if (!info) return;
    const b = chipFor(el);
    const r = results.get(id);
    if (info.short) setChip(b, "na", "—", "", `${T.score}: ${T.short}`);
    else if (r?.provisional) setChip(b, String(lvOf(r.score)), r.score, T.prov, `${T.score} ${r.score}, ${T.prov}`), paintHighlights(id);
    else if (!r || r.failed) setChip(b, r?.failed ? "na" : "wait", r?.failed ? "!" : "…", "", `${T.score}: ${r?.failed ? T.failed : T.checking}`);
    else {
      const folded = S.foldHigh && r.score >= 80 && el.dataset.xaiFold !== "0";
      if (folded) el.dataset.xaiFold = "1";
      setChip(b, String(lvOf(r.score)), r.score, folded ? T.folded : r.source === "local" ? T.local : "", `${T.score} ${r.score}, ${T.verdict[lvOf(r.score)]}`);
      paintHighlights(id);
    }
    b.classList.toggle("xai-on", ui.noteId() === id);
  }

  // ---------- 排队检测 ----------
  function enqueue(el, force = false) {
    if (!pageAllowed() || el.closest(EXCLUDE_SEL)) return;
    const text = textOf(el);
    let info = state.get(el);
    if (!force && info && info.text === text) return;
    if (!text) return;
    const id = info?.id ?? String(++seq);
    info = { id, text, kind: kindOf(el), short: visibleLen(text) < MIN_CHARS };
    state.set(el, info);
    byId.set(id, el);
    results.delete(id);
    if (!info.short) {
      pending.add(id);
      queue.set(id, { id, kind: info.kind, text, force });
      flushTimer ??= setTimeout(flush, 350); // 固定节拍发出，不会因为页面一直在变而一直往后拖
    }
    render(id);
    ui.update();
  }

  // 每 3 条一个请求，同时发出，哪个先回来先显示，不用等整屏
  const CHUNK = 3;
  function flush() {
    flushTimer = null;
    const items = [...queue.values()];
    queue.clear();
    if (!items.length || !active) return;
    if (!chrome.runtime?.id) {
      // 插件被重新加载过，这个页面上的旧脚本已经失效
      for (const it of items) pending.delete(it.id);
      ui.toast(T.stale);
      ui.update();
      return;
    }
    for (let i = 0; i < items.length; i += CHUNK) send(items.slice(i, i + CHUNK));
  }

  async function send(items) {
    inflight++;
    ui.update();
    let res = null;
    const t0 = Date.now();
    try {
      // 后台 90 秒没回话就不等了，退回本地规则
      res = await Promise.race([chrome.runtime.sendMessage({ type: "score", items, lang: LANG }), new Promise((ok) => setTimeout(() => ok({ error: { code: "timeout" } }), 90000))]);
    } catch (e) {
      console.warn("[AI score]", e);
      res = { error: { code: "api", message: String(e?.message ?? e) } };
    }
    lastSend = { ms: Date.now() - t0, n: items.length, got: Object.keys(res?.results ?? {}).length, err: res?.error?.code ?? null, src: Object.values(res?.results ?? {})[0]?.source ?? null };
    inflight--;
    for (const it of items) {
      if (!byId.has(it.id)) continue; // 已经停止检测
      pending.delete(it.id);
      const r = res?.results?.[it.id];
      // 模型没给出结果（超时 / 出错）时才退回本地规则，并在分数旁标「本地」
      const loc = r ? null : localScore(it.text);
      results.set(it.id, r ?? (loc ? { ...loc, source: "local", error: res?.error?.code ?? "missing" } : { failed: true }));
      try {
        if (active) render(it.id);
      } catch (e) {
        console.warn("[AI score] render", e); // 一条画不出来不能拖住其它条
      }
    }
    if (res?.error) {
      runErr = res.error;
      ui.onRunError(res.error);
    }
    ui.update();
    ui.refreshNote();
  }

  const observed = new WeakSet();
  const io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        if (!e.isIntersecting || harvesting) continue;
        io.unobserve(e.target);
        observed.delete(e.target);
        if (active) enqueue(e.target);
      }
    },
    { rootMargin: "400px 0px" }
  );

  function scan(root = document) {
    if (!active || !pageAllowed()) return;
    if (root === document) deepMark();
    const els = [...(root.querySelectorAll?.(TEXT_ALL) ?? [])];
    if (root.matches?.(TEXT_ALL)) els.push(root);
    els.forEach((el) => {
      if (el.closest(EXCLUDE_SEL)) return;
      const info = state.get(el);
      if (info && info.text === textOf(el)) {
        // X 重新渲染后可能丢了我们的标签，补回来
        if (!el.nextElementSibling?.classList.contains("xai-chip")) render(info.id);
        return;
      }
      if (observed.has(el)) return;
      observed.add(el);
      io.observe(el);
    });
  }

  const mo = new MutationObserver((muts) => {
    for (const m of muts) {
      for (const n of m.addedNodes) if (n.nodeType === 1) scan(n);
      const t = (m.target.nodeType === 1 ? m.target : m.target.parentElement)?.closest?.(TEXT_ALL);
      if (t && state.has(t)) enqueue(t);
    }
  });

  function start() {
    if (active) return;
    active = true;
    runErr = null;
    startedAt = Date.now();
    if (!pageAllowed()) ui.toast(T.pageOff);
    else
      setTimeout(() => {
        if (active && pageAllowed() && !byId.size && !document.querySelector(TEXT_ALL)) ui.toast(T.noPosts);
      }, 4000);
    scan();
    mo.observe(document.body, { childList: true, subtree: true, characterData: true });
    ui.update();
  }

  function stop() {
    active = false;
    mo.disconnect();
    clearTimeout(flushTimer);
    flushTimer = null;
    queue.clear();
    pending.clear();
    document.querySelectorAll(".xai-chip").forEach((n) => n.remove());
    document.querySelectorAll("[data-xai-fold]").forEach((n) => delete n.dataset.xaiFold);
    if (canHL) [hl4, hl3, hlF].forEach((h) => h.clear());
    rangesById.clear();
    document.querySelectorAll(TEXT_ALL).forEach((el) => {
      state.delete(el);
      observed.delete(el);
      io.unobserve(el);
      delete el.dataset.xaiText;
    });
    byId.clear();
    results.clear();
    ui.closeNote();
    ui.update();
  }

  function restart() {
    stop();
    start();
  }

  function recheck(id) {
    const el = byId.get(id);
    if (el) enqueue(el, true);
  }


  // ================= 成分报告（在别人主页测 TA 的成分） =================
  const personas = new Map(); // handle -> { status: wait | done | few | err, name, avatar, n, result }
  // 特征标签的图标和颜色
  const TAG_META = { hype: ["📣", "#e0245e"], jargon: ["🧩", "#7c5cff"], yesman: ["🙌", "#f5891f"], gm: ["☀️", "#c98a00"], translator: ["🌐", "#3b8bf6"], unhinged: ["🤪", "#14a395"], support: ["🎧", "#536471"], oneword: ["💬", "#0ea5e9"], meme: ["🃏", "#d946ef"], online: ["🏄", "#06b6d4"], plug: ["🛒", "#ea580c"], caps: ["📢", "#dc2626"], exclaim: ["❗", "#e11d48"], superl: ["🏆", "#b45309"], essay: ["📜", "#92400e"], caveat: ["⚖️", "#475569"], lurker: ["🤿", "#0369a1"], vague: ["🔮", "#7e22ce"], doom: ["🌋", "#9f1239"], chart: ["📉", "#0f766e"], shill: ["💰", "#ca8a04"], hook: ["🪝", "#4f46e5"], soup: ["🍲", "#c2410c"], farm: ["🎣", "#2563eb"], humble: ["💅", "#be185d"] };
  const primaryCol = () => document.querySelector('[data-testid="primaryColumn"]') ?? document.querySelector("main") ?? document.body;

  function profileInfo(handle) {
    const col = primaryCol();
    const name = (col.querySelector('[data-testid="UserName"]')?.innerText ?? "").split("\n").map((x) => x.trim()).filter(Boolean)[0] ?? document.title.match(/^(?:\(\d+\+?\)\s*)?(.+?)\s*[（(]@/)?.[1] ?? handle;
    const avatar = col.querySelector(`[data-testid="UserAvatar-Container-${handle}"] img`)?.src ?? col.querySelector('a[href$="/photo"] img')?.src ?? [...col.querySelectorAll('img[src*="profile_images"]')].find((i) => !i.closest("article"))?.src ?? "";
    return { col, name, avatar };
  }

  // 入口放在「正在关注 / 关注者」那一行下面；找不到就放在简介或名字下面
  function pillAnchor(col, handle) {
    const fl = col.querySelector(`a[href="/${handle}/following" i]`);
    const fw = col.querySelector(`a[href="/${handle}/verified_followers" i], a[href="/${handle}/followers" i]`);
    if (fl && fw) {
      let n = fl;
      while (n.parentElement && !n.parentElement.contains(fw)) n = n.parentElement;
      if (n.parentElement && n.parentElement !== col) return n.parentElement;
    }
    return col.querySelector('[data-testid="UserDescription"]') ?? col.querySelector('[data-testid="UserName"]');
  }

  function paintPill(pill, handle) {
    const p = personas.get(handle);
    let lv = "", html, label;
    if (!p) (html = `<i class="xai-mix"></i>${esc(T.pEntry)}`), (label = T.pEntry);
    else if (p.status === "wait") (lv = "wait"), (html = `<i class="xai-dot"></i>${esc(T.pReading)}`), (label = T.pReading);
    else if (p.status === "few") (lv = "na"), (html = `<i class="xai-dot"></i>${esc(T.pFew)}`), (label = T.pFew);
    else if (p.status === "err") (lv = "na"), (html = `<i class="xai-dot"></i>${esc(T.pErr)}`), (label = T.pErr);
    else {
      const l = lvOf(p.result.score);
      lv = String(l);
      html = `<i class="xai-dot"></i><b>${esc(T.titles[l][0])}</b><span class="xai-n">${p.result.score}</span>`;
      label = `${T.pName}: ${T.titles[l][0]} ${p.result.score}`;
    }
    if (pill.dataset.lv !== lv || pill.innerHTML !== html) {
      pill.dataset.lv = lv;
      pill.innerHTML = html;
      pill.setAttribute("aria-label", label);
    }
    pill.classList.toggle("xai-on", ui.personaOpen() === handle);
  }

  function ensurePill() {
    const handle = profileHandle();
    document.querySelectorAll(".xai-pchip").forEach((x) => x.dataset.handle !== handle && x.remove());
    if (!handle) return;
    let pill = document.querySelector(".xai-pchip");
    if (!pill) {
      const anchor = pillAnchor(primaryCol(), handle);
      if (!anchor) return;
      pill = document.createElement("button");
      pill.type = "button";
      pill.className = "xai-pchip";
      pill.dataset.handle = handle;
      pill.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        onPill(handle);
      });
      anchor.insertAdjacentElement("afterend", pill);
    }
    paintPill(pill, handle);
  }
  const repaintPill = () => document.querySelectorAll(".xai-pchip").forEach((x) => paintPill(x, x.dataset.handle));

  function onPill(handle) {
    if (!S.setupDone) return ui.togglePanel(true, "cfg");
    const p = personas.get(handle);
    if (p && p.status !== "err") return ui.openPersona(handle);
    runPersona(handle);
  }

  // 读 TA 最近的原创帖子（转帖、别人的帖子、引用里的内容都不算）。
  // X 的时间线是虚拟滚动：页面里同时只保留屏幕附近的几条帖子，停在主页顶部时往往只有三四条，
  // 所以帖子要边滚边攒，不够时自动往下翻几屏。
  const postStore = new Map(); // handle -> Map(key -> post)
  const harvested = new WeakSet(); // 已经读过的 article 元素
  const WANT = 12, MIN_POSTS = 5, STORE_MAX = 60;
  let harvesting = false; // 自动翻页读帖子时，暂停给路过的帖子打分
  function harvest(handle) {
    let store = postStore.get(handle);
    if (!store) postStore.set(handle, (store = new Map()));
    const me = "@" + handle.toLowerCase();
    for (const a of postRoots(primaryCol())) {
      if (harvested.has(a)) continue;
      const inQuote = (x) => inQuoteOf(a, x);
      // 作者：优先看名字那一行；没有这个标记就取帖子里第一个「@某某」
      let mine = null;
      const un = [...a.querySelectorAll('[data-testid="User-Name"]')].find((x) => !inQuote(x));
      if (un) mine = !!un.querySelector(`a[href="/${handle}" i]`) || un.innerText.toLowerCase().split(/\s/).includes(me);
      else {
        const at = [...a.querySelectorAll("a, span")].find((x) => !x.children.length && /^@\w{1,15}$/.test(x.textContent.trim()) && !inQuote(x));
        if (at) mine = at.textContent.trim().toLowerCase() === me;
      }
      if (mine == null) continue; // 还没渲染完，下次再看
      if (!mine) {
        harvested.add(a);
        continue;
      }
      if (store.size >= STORE_MAX) continue;
      const tEl = textEls(a).find((x) => !inQuote(x));
      const text = tEl ? textOf(tEl) : "";
      const media = [...a.querySelectorAll('[data-testid="tweetPhoto"], [data-testid="videoPlayer"], [data-testid="card.wrapper"], img[src*="/media/"], img[src*="video_thumb"], img[src*="card_img"], video')].some((m) => !inQuote(m));
      if (!text && !media) continue; // 正文可能还没出来，下次再看
      harvested.add(a);
      const time = timeOf(a);
      const key = text + "|" + time;
      if (!store.has(key)) store.set(key, { text, time, media, reply: /^(Replying to|回复|回覆)\s*@/m.test(a.innerText) });
    }
    return store.size;
  }
  // 最近的 20 条，新的在前
  function collectPosts(handle) {
    harvest(handle);
    return [...postStore.get(handle).values()].sort((x, y) => (Date.parse(y.time) || 0) - (Date.parse(x.time) || 0)).slice(0, 20);
  }

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  // 时间线在哪个容器里滚：一般是整个窗口，X 改版后也可能是页面里的某个区域
  function scroller() {
    const from = primaryCol().querySelector("time[datetime]") ?? primaryCol();
    for (let n = from.parentElement; n && n !== document.body && n !== document.documentElement; n = n.parentElement) {
      const oy = getComputedStyle(n).overflowY;
      if ((oy === "auto" || oy === "scroll") && n.scrollHeight > n.clientHeight + 40) return n;
    }
    return null;
  }
  let lastLoad = null;
  // 自动往下翻，直到攒够帖子或翻到底，然后回到原来的位置
  async function loadMore(handle, onStep) {
    const sc = scroller();
    const getY = () => (sc ? sc.scrollTop : scrollY);
    const setY = (y) => (sc ? sc.scrollTo({ top: y, behavior: "instant" }) : scrollTo({ top: y, behavior: "instant" }));
    const y0 = getY();
    let stuck = 0, steps = 0;
    harvesting = true;
    try {
      for (let i = 0; i < 18 && harvest(handle) < WANT && profileHandle() === handle; i++) {
        const before = getY();
        const had = harvest(handle);
        setY(before + Math.round((sc ? sc.clientHeight : innerHeight) * 0.85));
        await sleep(450);
        if (getY() === before) {
          // 滚不动：可能到底了，也可能滚动的不是这个容器。让最后一条帖子滚进视野再试
          postRoots(primaryCol()).at(-1)?.scrollIntoView({ block: "start", behavior: "instant" });
          await sleep(60);
          if (getY() !== before) await sleep(400);
        }
        steps++;
        stuck = getY() === before && harvest(handle) === had ? stuck + 1 : 0;
        if (stuck >= 3) break;
        onStep?.(harvest(handle));
      }
    } finally {
      lastLoad = { steps, stuck, scroller: sc ? "element" : "window", moved: Math.round(getY() - y0) };
      if (profileHandle() === handle) setY(y0);
      await sleep(60);
      harvesting = false;
      // 翻页期间路过的帖子没打分，现在重新看一遍哪些在屏幕上
      document.querySelectorAll(TEXT_ALL).forEach((el) => observed.has(el) && (io.unobserve(el), io.observe(el)));
    }
  }

  // ---------- 诊断信息：只有页面结构和运行状态，不含帖子内容、用户名、Key ----------
  function diag() {
    const q = (sel, root = document) => root.querySelectorAll(sel).length;
    const col = primaryCol();
    const h = profileHandle();
    const path = location.pathname.split("/").filter(Boolean).map((x, i) => (/^\d{5,}$/.test(x) ? "<id>" : i === 0 && !RESERVED.has(x.toLowerCase()) ? "<user>" : x)).join("/");
    const clean = (v) => String(v).replace(/(Container-).*/, "$1*").replace(/\d{5,}/g, "#").slice(0, 40);
    const ids = new Map();
    for (const e of col.querySelectorAll("[data-testid]")) ids.set(clean(e.dataset.testid), (ids.get(clean(e.dataset.testid)) ?? 0) + 1);
    const roots = postRoots(col);
    const mode = domMode;
    const skel = (e, d = 0) => {
      if (d > 9 || e.closest?.(".xai-chip")) return "";
      const tag = e.tagName.toLowerCase() + (e.dataset.testid ? `[${clean(e.dataset.testid)}]` : "") + (e.getAttribute("role") ? `(${e.getAttribute("role")})` : "") + (e.hasAttribute("lang") ? "{lang}" : "") + (e.hasAttribute("dir") ? "{dir}" : "");
      const kids = [...e.children].filter((c) => !/^(svg|path|g|img)$/i.test(c.tagName)).map((c) => skel(c, d + 1)).filter(Boolean);
      const own = [...e.childNodes].some((n) => n.nodeType === 3 && n.data.trim()) ? "“…”" : "";
      const plain = /^(div|span)$/.test(tag) && !own;
      if (plain && kids.length === 1) return kids[0];
      if (plain && !kids.length) return "";
      return tag + own + (kids.length ? `>${kids.length > 1 ? "(" + kids.join("+") + ")" : kids[0]}` : "");
    };
    const first = roots[0];
    const store = h ? postStore.get(h) : null;
    const lines = [
      `AI Score ${chrome.runtime.getManifest?.().version ?? "?"} · ui ${LANG} · html lang ${document.documentElement.lang || "-"} · ${navigator.userAgent.match(/Chrome\/[\d.]+/)?.[0] ?? "?"} · ${innerWidth}x${innerHeight}`,
      `page /${path} · allowed ${pageAllowed()} · profile ${!!h} · host ${location.host}`,
      `dom primaryColumn ${q('[data-testid="primaryColumn"]')} · tweet ${q('article[data-testid="tweet"]')} · article ${q("article")} · role=article ${q('[role="article"]')} · cell ${q('[data-testid="cellInnerDiv"]')} · tweetText ${q('[data-testid="tweetText"]')} · User-Name ${q('[data-testid="User-Name"]')} · time ${q("time[datetime]")} · statusLinks ${q('article a[href*="/status/"]')} · nestedArticle ${q("article article")} · main ${q("main")} · [lang] ${q("div[lang],span[lang]", col)} · marked ${q("[data-xai-text]")} · chips ${q(".xai-chip")} · shadowHosts ${[...col.querySelectorAll("*")].filter((e) => e.shadowRoot).length} · iframes ${q("iframe")}`,
      `find mode ${mode} · posts ${roots.length} · withText ${roots.filter((r) => r.querySelector(TEXT_ALL)).length} · scroller ${scroller() ? "element" : "window"} · scrollY ${Math.round(scrollY)}/${document.documentElement.scrollHeight}`,
      `run active ${active} · ${startedAt ? Math.round((Date.now() - startedAt) / 1000) + "s" : "-"} · seen ${byId.size} · results ${results.size} · final ${[...results.values()].filter((r) => r.score != null && !r.provisional).length} · pending ${pending.size} · inflight ${inflight} · queue ${queue.size} · harvesting ${harvesting} · heur ${typeof XAI_HEUR}`,
      `cfg backend ${S.backend} · provider ${S.provider} · model ${curModel() || "-"} · verified ${!!S.verified[S.provider]} · setup ${!!S.setupDone} · err ${runErr ? runErr.code + (runErr.status ? "/" + runErr.status : "") : "-"} · lastSend ${lastSend ? JSON.stringify(lastSend) : "-"}`,
      `persona store ${store ? store.size : "-"} · status ${h ? personas.get(h)?.status ?? "-" : "-"} · lastLoad ${lastLoad ? JSON.stringify(lastLoad) : "-"} · busy ${personaBusy.size}`,
      `testids ${[...ids].sort((a, b) => b[1] - a[1]).slice(0, 40).map(([k, n]) => `${k}×${n}`).join(" ")}`,
      `post0 ${first ? skel(first).slice(0, 1500) : "-"}`,
    ];
    return lines.join("\n");
  }

  const personaBusy = new Set();
  async function runPersona(handle, force = false) {
    if (personaBusy.has(handle)) return ui.openPersona(handle);
    personaBusy.add(handle);
    try {
      const { name, avatar } = profileInfo(handle);
      const setWait = (n) => {
        personas.set(handle, { name, avatar, n, status: "wait" });
        repaintPill();
      };
      setWait(harvest(handle));
      ui.openPersona(handle);
      if (postStore.get(handle).size < WANT)
        await loadMore(handle, (n) => {
          setWait(n);
          ui.refreshPersona();
        });
      const posts = collectPosts(handle);
      const base = { name, avatar, n: posts.length, posts };
      if (posts.length < MIN_POSTS) {
        console.info("[AI score] persona: too few posts", { handle, found: posts.length, posts: postRoots(primaryCol()).length, mode: domMode, lastLoad });
        personas.set(handle, { ...base, status: "few" });
        repaintPill();
        return ui.refreshPersona();
      }
      setWait(posts.length);
      ui.refreshPersona();
      let r = null;
      try {
        r = await chrome.runtime.sendMessage({ type: "persona", handle, name, posts, lang: LANG, force });
      } catch (e) {
        console.warn("[AI score]", e);
      }
      personas.set(handle, r?.result ? { ...base, status: "done", result: r.result, error: r.error } : { ...base, status: "err" });
      repaintPill();
      ui.refreshPersona();
    } finally {
      personaBusy.delete(handle);
    }
  }

  // 页面是单页应用，换页面时补上入口、按新页面决定要不要打分
  let lastPath = location.pathname;
  const tick = setInterval(() => {
    if (!alive()) return clearInterval(tick); // 让位给新注入的脚本
    ui.ensureHost();
    if (location.pathname !== lastPath) {
      lastPath = location.pathname;
      ui.closeNote();
      if (active) scan();
      ui.update();
    }
    ensurePill();
    if (active && !harvesting) scan(); // 兜底：就算没收到页面变化的通知，也定时再找一遍
    const h = profileHandle();
    if (h) harvest(h); // 用户自己往下滚的时候顺手把帖子攒下来
  }, 600);

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  // ================= 插件自有界面（Shadow DOM） =================
  const ICON = {
    x: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    refresh: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v4h-4"/></svg>',
    chart: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 20V13M10 20V8M15 20v-5M20 20V5"/></svg>',
    share: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>',
    gear: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M12 2.8l7.8 4.6v9.2L12 21.2l-7.8-4.6V7.4z"/><circle cx="12" cy="12" r="3"/></svg>',
    key: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2 2M14 9l2 2"/></svg>',
    lock: '<svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 10V8a5 5 0 0 1 10 0v2h1a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2zm2 0h6V8a3 3 0 0 0-6 0z"/></svg>',
    eye: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
    chev: '<svg class="chev" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
    ok: '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>',
    err: '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/></svg>',
    short: '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h9M4 17h5"/></svg>',
  };

  const CSS_TEXT = `
:host{all:initial;--ui:"XAI Outfit",-apple-system,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;--num:"XAI Barlow","Barlow Condensed","DIN Condensed",system-ui,sans-serif;
  --ink:#0f1419;--sub:#536471;--line:#eff3f4;--off:#e6ecf0;--frame:#eef0f4;--panel:#fff;--field:#f4f5f8;--pri:#3b8bf6;--pri2:#2f7ef0;--blue:#1d9bf0;
  --s0:#14a395;--s1:#86bf3c;--s2:#f2be1a;--s3:#f5891f;--s4:#e0245e;--t0:#0b7268;--t1:#4e7a16;--t2:#8a6a00;--t3:#a8520a;--t4:#c01848;
  --bsh:0 1px 2px rgba(16,24,40,.06),0 3px 8.5px rgba(16,24,40,.07);--fsh:0 1px 0 rgba(255,255,255,.7) inset,0 17px 33.5px -11px rgba(16,24,40,.22),0 2px 4px rgba(16,24,40,.06);
  font:11.5px/15.5px var(--ui);color:var(--ink)}
:host([data-theme=dim]){--ink:#f7f9f9;--sub:#8b98a5;--line:#38444d;--off:#38444d;--frame:#202d39;--panel:#15202b;--field:#1e2a36;--bsh:0 1px 2px rgba(0,0,0,.3);--fsh:0 1px 0 rgba(255,255,255,.06) inset,0 17px 33.5px -11px rgba(0,0,0,.6);--t4:#ff6b97;--t3:#ffa45c;--t2:#f2c94c;--t1:#a6d45f;--t0:#3cc9b9}
:host([data-theme=dark]){--ink:#e7e9ea;--sub:#71767b;--line:#2f3336;--off:#2f3336;--frame:#16181c;--panel:#000;--field:#16181c;--bsh:0 1px 2px rgba(0,0,0,.4);--fsh:0 0 0 1px #2f3336 inset,0 17px 33.5px -11px rgba(0,0,0,.7);--t4:#ff6b97;--t3:#ffa45c;--t2:#f2c94c;--t1:#a6d45f;--t0:#3cc9b9}
*{box-sizing:border-box}
button{font:inherit;color:inherit}
button:focus-visible,input:focus-visible,a:focus-visible{outline:2px solid var(--pri);outline-offset:2px}
.logo{display:block;flex:none;border-radius:22%}
.fx{position:fixed;font-family:var(--ui);background:var(--frame);border-radius:19.5px;padding:5.5px;box-shadow:var(--fsh);display:flex;flex-direction:column;gap:5.5px;color:var(--ink)}
.fh{display:flex;align-items:center;gap:8.5px;padding:4px 4px 3px 5.5px}
.fh b{font-size:15px;font-weight:500;letter-spacing:-.01em}
.sp{flex:1}
.cb{all:unset;width:28px;height:28px;border-radius:50%;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;color:var(--ink);cursor:pointer;flex:none}
.cb:hover{filter:brightness(.97)}
.pn{background:var(--panel);border-radius:14px;padding:11px}
.sbtn{all:unset;padding:5.5px 10px;border-radius:999px;background:var(--panel);box-shadow:var(--bsh);font-size:10px;color:var(--ink);cursor:pointer;white-space:nowrap}
.prim{all:unset;box-sizing:border-box;display:block;text-align:center;padding:10.5px 0;border-radius:999px;background:linear-gradient(var(--pri),var(--pri2));color:#fff;font-size:12.5px;font-weight:500;cursor:pointer;box-shadow:0 4px 11px -4px color-mix(in srgb,var(--pri) 70%,transparent)}
.prim:hover{filter:brightness(1.05)}
.prim[disabled]{background:var(--off);color:var(--sub);box-shadow:none;cursor:default;filter:none}
.prim .sp2{display:inline-block;width:11px;height:11px;border-radius:50%;border:2px solid rgba(255,255,255,.4);border-top-color:#fff;vertical-align:-2px;margin-right:5.5px;animation:spin 1s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.prim .sp2,.spin{animation:none!important}}

/* 悬浮按钮 */
.dock{position:fixed;right:0;font-family:var(--ui);display:flex;flex-direction:column;align-items:center;gap:5.5px;padding:5.5px 8.5px 5.5px 5.5px;border-radius:22.5px 0 0 22.5px;background:var(--frame);box-shadow:var(--fsh);user-select:none}
.fab{all:unset;position:relative;width:36.5px;height:36.5px;border-radius:50%;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;cursor:pointer;touch-action:none}
.fab .spin{position:absolute;inset:-2px;border-radius:50%;border:2px solid transparent;border-top-color:var(--pri);border-right-color:var(--pri);animation:spin 1s linear infinite;display:none}
.dock.busy .fab .spin{display:block}
.bdg{position:absolute;right:-7px;top:-5.5px;height:15.5px;padding:0 5px 0 4px;border-radius:7.5px;display:none;align-items:center;gap:3px;background:#0f1012;font:600 11.5px/1 var(--num);color:#fff;border:2px solid var(--frame)}
.bdg.show{display:flex}
.bdg i{width:4px;height:4px;border-radius:50%}
.gr{all:unset;width:28px;height:28px;border-radius:50%;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;color:var(--ink);cursor:pointer}
.gr.on{background:var(--pri);color:#fff}
.tip{position:absolute;right:56px;top:10px;display:flex;align-items:center;gap:7px;white-space:nowrap;background:#0f1012;color:#fff;padding:8.5px 11px 8.5px 8.5px;border-radius:11px;font-size:11.5px;pointer-events:none;opacity:0;transform:translateX(4px);transition:opacity .15s,transform .15s}
.fab:hover ~ .tip{opacity:1;transform:none}
.dock.open .tip{display:none}
.kbd{font-size:10px;padding:2px 4px;border-radius:3.5px;background:rgba(255,255,255,.14)}

/* 面板（设置页） */
.panel{width:269px;max-height:calc(100vh - 22.5px);overflow:auto;scrollbar-width:thin;display:none}
.panel.show{display:flex}
.blk{display:flex;align-items:center;gap:8.5px;background:#0f1012;color:#fff;border-radius:12.5px;padding:8.5px 8.5px 8.5px 11px;font-size:11px;line-height:15px}
.blk .t{flex:1;min-width:0}.blk .t span{color:#a3a9b2}
.pulse{width:5.5px;height:5.5px;border-radius:50%;flex:none;background:var(--s2);box-shadow:0 0 0 3px color-mix(in srgb,var(--s2) 30%,transparent)}
.blk.done .pulse{background:var(--s0);box-shadow:0 0 0 3px color-mix(in srgb,var(--s0) 30%,transparent)}
.blk.bad .pulse{background:var(--s4);box-shadow:0 0 0 3px color-mix(in srgb,var(--s4) 30%,transparent)}
.blk .sbtn{background:#fff;color:#0f1012;box-shadow:none}
.prog{height:3px;border-radius:2px;background:rgba(255,255,255,.18);margin-top:5.5px;overflow:hidden}.prog i{display:block;height:100%;background:#fff;border-radius:2px;transition:width .3s}
.tabs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3px;padding:3px;border-radius:999px;background:var(--panel)}
.tabs button{all:unset;text-align:center;padding:7.5px 0;border-radius:999px;font-size:11.5px;cursor:pointer;color:var(--ink)}
.tabs button.on{background:var(--pri);color:#fff}
.lb{display:flex;justify-content:space-between;align-items:baseline;font-size:11px;margin:10px 0 5.5px}
.lb:first-child{margin-top:0}
.lb a,.lb button{all:unset;font-size:10px;color:var(--pri);cursor:pointer}
.sel{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:7px;background:var(--field);border-radius:11px;padding:4px 8.5px 4px 4px;cursor:pointer;font-size:11.5px}
.sel.dis{opacity:.5;cursor:default}
.sel .chev{color:var(--sub);flex:none}
.sel .nm{padding-left:4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tag{display:inline-block;font-size:10px;padding:2px 5.5px;border-radius:999px;background:var(--field);color:var(--sub);white-space:nowrap}
.sel .tag{background:var(--panel)}
.pv{width:24px;height:24px;border-radius:7px;display:grid;place-items:center;background:#fff;color:#0f1012;box-shadow:0 0 0 1px rgba(16,24,40,.08),0 1px 2px rgba(16,24,40,.06);flex:none}
.pv svg{width:14px;height:14px}
.fld{display:flex;align-items:center;gap:7px;background:var(--field);border-radius:11px;padding:4px 4px 4px 5.5px}
.fld.plain{padding:4px 8.5px}
.fld.err{box-shadow:0 0 0 2px var(--s4) inset;background:color-mix(in srgb,var(--s4) 6%,var(--panel))}
.fld.ok{box-shadow:0 0 0 2px var(--s0) inset}
.ki{width:24px;height:24px;border-radius:50%;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;color:var(--pri);flex:none}
.fld input{all:unset;flex:1;min-width:0;color:var(--ink);font-size:11.5px;line-height:18.5px}
.fld input.mask{-webkit-text-security:disc;letter-spacing:.12em}
.fld input.mask:placeholder-shown{-webkit-text-security:none;letter-spacing:0}
.fld input::placeholder{color:var(--sub);letter-spacing:0}
.eye{all:unset;width:22.5px;height:22.5px;border-radius:50%;display:grid;place-items:center;color:var(--sub);cursor:pointer;flex:none}
.msg{display:flex;gap:4px;align-items:flex-start;margin-top:5.5px;font-size:10px;line-height:14px}
.msg svg{flex:none;margin-top:1px}
.msg.e{color:var(--t4)}.msg.g{color:var(--t0)}.msg.n{color:var(--sub)}
.msg .sbtn{margin-left:auto;padding:3px 7px}
.safe{display:flex;align-items:flex-start;gap:4px;margin-top:8.5px;font-size:10px;line-height:14px;color:var(--sub)}
.safe svg{color:var(--pri);flex:none;margin-top:1px}
.pn:has(>.dd){position:relative}
.dd{position:absolute;z-index:6;width:calc(100% - 22px);box-sizing:border-box;background:var(--panel);border-radius:11px;box-shadow:0 8.5px 22.5px -5.5px rgba(16,24,40,.25),0 0 0 1px var(--line);padding:4px;margin-top:4px;max-height:168px;overflow:auto}
.dd button{all:unset;box-sizing:border-box;width:100%;display:flex;justify-content:space-between;gap:5.5px;padding:6.5px 7px;border-radius:7px;font-size:11px;cursor:pointer}
.dd button:hover,.dd button.on{background:var(--field)}
.dd button.on{font-weight:600}
.dd button span{color:var(--sub);font-size:10px;font-weight:400}
.pdd{max-height:none}
.pdd hr{border:0;border-top:1px solid var(--line);margin:4px 6px}
.pdd .pv svg,.sel .pv svg{color:var(--ink)}
.pdd button{justify-content:flex-start;align-items:center;gap:7px;padding:3.5px 7px 3.5px 3.5px}
.pdd button b{font-weight:500}
.pdd button.on b{font-weight:600}
.pdd .pv{width:19.5px;height:19.5px;border-radius:5.5px}.pdd .pv svg{width:12px;height:12px}
.pdd i.o{margin-left:auto;font-style:normal;font-size:10px;color:var(--sub)}
.sel.open .chev{transform:rotate(180deg)}
.rw{display:flex;align-items:center;justify-content:space-between;gap:8.5px;padding:5.5px 0;font-size:11.5px}
.rw + .rw{border-top:1px solid var(--line)}
.sw{all:unset;width:31px;height:18px;border-radius:9px;background:var(--off);position:relative;flex:none;cursor:pointer}
.sw:after{content:"";position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2);transition:left .15s}
.sw[aria-checked=true]{background:var(--pri)}.sw[aria-checked=true]:after{left:14.5px}
.fb{display:flex;align-items:center;gap:5.5px;padding:0 4px 3px;font-size:10px;color:var(--sub)}
.fb .lnk{all:unset;color:var(--pri);cursor:pointer}
.empty{text-align:center;padding:7px 4px 4px}
.empty .ic{width:36.5px;height:36.5px;margin:0 auto 8.5px;border-radius:50%;background:var(--field);display:grid;place-items:center;color:var(--sub)}
.empty b{display:block;font-size:13.5px;font-weight:600;margin-bottom:4px}
.empty p{margin:0;font-size:11px;line-height:15.5px;color:var(--sub)}
.dist{display:flex;gap:2px;align-items:flex-end;height:31px;margin-top:3px}
.dist i{flex:1;border-radius:3px 3px 2px 2px;min-height:4px}
.ends{display:flex;justify-content:space-between;font-size:10px;color:var(--sub);margin-top:4px}
.toprow{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;justify-content:space-between;gap:7px;padding:5.5px 0;font-size:11px;cursor:pointer}
.toprow + .toprow{border-top:1px solid var(--line)}
.toprow .who{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.toprow .who span{color:var(--sub)}
.mchip{display:inline-flex;align-items:center;gap:4px;height:17px;padding:0 6.5px;border-radius:999px;background:var(--field);color:var(--sub);font-size:10px;white-space:nowrap;flex:none}
.mchip b{font:600 12.5px/1 var(--num);color:var(--ink)}
.d8{width:5.5px;height:5.5px;border-radius:50%;flex:none}
.sum-row{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:7px;cursor:pointer}
.sum-row .ch{font-size:10px;color:var(--pri);margin-left:auto}

/* 批注卡片 */
.note{position:absolute;width:238px}
.lk{position:absolute;height:0;border-top:1.5px dashed color-mix(in srgb,var(--s4) 55%,transparent)}
.vd{display:flex;align-items:center;gap:10px}
.big{font:600 53px/.82 var(--num);letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.vt{display:flex;flex-direction:column;gap:4px;align-items:flex-start}
.vt small{font-size:10px;color:var(--sub);display:flex;align-items:center;gap:4px}
.pill{display:inline-block;padding:3px 7px;border-radius:999px;font-size:11px;font-weight:500}
.trk{position:relative;margin:12.5px 3px 4px;height:5.5px;border-radius:999px;background:linear-gradient(90deg,var(--s0),var(--s1) 30%,var(--s2) 50%,var(--s3) 70%,var(--s4))}
.knob{position:absolute;top:50%;width:12.5px;height:12.5px;margin:-6.5px 0 0 -6.5px;border-radius:50%;background:#fff;box-shadow:0 0 0 2px var(--kc),0 2px 4px rgba(0,0,0,.2)}
.sum{margin:10px 0 0;font-size:11.5px;line-height:17px}
.evs{list-style:none;margin:0;padding:4px;display:flex;flex-direction:column;gap:3px}
.evs li{padding:7px 8.5px;border-radius:10px}
.evs li[data-i]{cursor:pointer}
.evs li[data-i]:hover,.evs li.on{background:var(--panel);box-shadow:var(--bsh)}
.evs q{quotes:"“" "”";display:block;font-size:11.5px;line-height:15.5px}
.evs small{display:block;font-size:10px;color:var(--sub);margin-top:2px}
.ff{display:flex;align-items:center;justify-content:space-between;gap:5.5px;padding:2px 5.5px 4px 8.5px;font-size:10px;color:var(--sub)}
.sk{height:8.5px;border-radius:4px;background:linear-gradient(90deg,var(--field),var(--line),var(--field));margin-top:7px}

.toast{position:fixed;right:59px;bottom:17px;background:#0f1012;color:#fff;padding:8.5px 11px;border-radius:11px;font:11px/1.3 var(--ui);opacity:0;transition:opacity .2s;pointer-events:none}
.toast.show{opacity:1}
/* 成分报告 */
.panel.pw{width:280px}
.who{display:flex;align-items:center;gap:7px}
.who .a{width:25px;height:25px;border-radius:50%;background:linear-gradient(135deg,#f6a,#fa6);flex:none;object-fit:cover}
.who b{display:block;font-size:11px;font-weight:600;max-width:140px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.who small{font-size:10px;color:var(--sub)}
.who .tg{margin-left:auto;font-size:10px;padding:2px 6px;border-radius:999px;background:var(--field);color:var(--sub);white-space:nowrap}
.vrd{display:flex;align-items:flex-end;gap:10px;margin-top:11px}
.vrd .ttl{font:700 24px/1.05 var(--ui);letter-spacing:-.01em}
.vrd .sub{font-size:10px;color:var(--sub);margin-top:4px;line-height:13px}
.pbig{margin-left:auto;text-align:right;font:600 45px/.82 var(--num);font-variant-numeric:tabular-nums}
.pbig small{display:block;font:400 10px/1 var(--ui);color:var(--sub);margin-top:4px;white-space:nowrap}
.tags{display:flex;flex-wrap:wrap;gap:4px}
.tg2{display:inline-flex;align-items:center;gap:5px;padding:3px 9px 3px 3px;border-radius:999px;background:color-mix(in srgb,var(--tc) 12%,var(--panel));color:color-mix(in srgb,var(--tc) 62%,var(--ink));font-size:10.5px;font-weight:500;white-space:nowrap}
.tg2 u{text-decoration:none;width:17px;height:17px;border-radius:50%;background:var(--panel);display:grid;place-items:center;font-size:10px;box-shadow:0 1px 2px rgba(16,24,40,.08)}
.roast{position:relative;margin:0;font-size:11px;line-height:16px;padding-left:18px}
.roast:before{content:"\\201C";position:absolute;left:0;top:-4px;font:700 28px/1 Georgia,serif;color:var(--pri)}
.lh{display:flex;align-items:baseline;justify-content:space-between;gap:7px}
.lh b{font:600 11.5px/1 var(--ui)}.lh span{font-size:10px;color:var(--sub)}
.stack{display:flex;gap:2px;height:11px;margin-top:10px}
.stack i{border-radius:3.5px;min-width:4px}.stack i:first-child{border-radius:5.5px 3.5px 3.5px 5.5px}.stack i:last-child{border-radius:3.5px 5.5px 5.5px 3.5px}.stack i:only-child{border-radius:5.5px}
.leg{display:grid;grid-template-columns:1fr 1fr;gap:7px 12.5px;margin-top:10px}
.leg div{display:flex;align-items:center;gap:5.5px;font-size:10.5px;min-width:0}
.leg div i{width:7px;height:7px;border-radius:2px;flex:none}
.leg div span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.leg div b{margin-left:auto;font:600 14px/1 var(--num)}
.leg div b small{font-size:10px;font-weight:500;color:var(--sub);margin-left:1px}
.btns{display:flex;gap:5.5px}.btns .prim{flex:1}
.ghost{all:unset;padding:0 12.5px;border-radius:999px;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;font-size:11px;cursor:pointer;white-space:nowrap}

`;

  const ui = (() => {
    const host = document.createElement("div");
    host.id = "xai-root";
    host.style.cssText = "position:absolute;top:0;left:0;width:0;height:0;z-index:2147483646;";
    const root = host.attachShadow({ mode: "open" });
    const LOGO_URL = chrome.runtime.getURL("icons/icon-128.png");
    const LOGO_SM = chrome.runtime.getURL("icons/icon-32.png");
    const logo = (n) => { const s = Math.round(n * 0.7); return `<img class="logo" width="${s}" height="${s}" alt="" draggable="false" src="${s < 20 ? LOGO_SM : LOGO_URL}">`; };
    const FEST_CSS = '\n/* ---------- 圣诞限定 ---------- */\n.snowfall{position:fixed;inset:0;pointer-events:none;overflow:hidden;display:none}\n:host(.fest.snow) .snowfall{display:block}\n.snowfall i{position:absolute;top:-30px;font-style:normal;color:#c3cfdb;text-shadow:0 0 2px rgba(255,255,255,.9);animation:xfall linear infinite;will-change:transform}\n@keyframes xfall{to{transform:translate3d(36px,calc(100vh + 60px),0) rotate(300deg)}}\n@media (prefers-reduced-motion:reduce){.snowfall{display:none!important}}\n:host(.fest) .fab::before{content:"";position:absolute;left:-7px;top:-9px;width:21px;height:18px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 48 40%22%3E%3Cpath d=%22M7 30C8 14 20 5 32 7c7 1.2 11 6 13 13l-6 3c-2-5-5-7-9-6 4 4 6 9 6 14z%22 fill=%22%23e0304a%22/%3E%3Cpath d=%22M7 30C8 14 20 5 32 7c-9 2-16 10-17 23z%22 fill=%22%23c2203a%22/%3E%3Crect x=%223%22 y=%2228%22 width=%2236%22 height=%229%22 rx=%224.5%22 fill=%22white%22/%3E%3Ccircle cx=%2243%22 cy=%2222%22 r=%225%22 fill=%22white%22/%3E%3C/svg%3E") center/contain no-repeat;transform:rotate(-16deg);filter:drop-shadow(0 1px 1px rgba(16,24,40,.25));pointer-events:none;z-index:2}\n:host(.fest) .dock::before{content:"";position:absolute;left:8px;right:10px;top:-3px;height:9px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%2296%22 height=%2220%22 viewBox=%220 0 96 20%22%3E%3Cpath d=%22M0 0H96V7Q90 19 82 7Q76 13 70 7Q62 20 52 7Q47 12 42 7Q34 17 26 7Q20 12 14 7Q7 16 0 7Z%22 fill=%22white%22/%3E%3C/svg%3E") left top/auto 9px repeat-x;filter:drop-shadow(0 1px .5px rgba(16,24,40,.18));pointer-events:none}\n:host(.fest) .fx::before{content:"";position:absolute;left:15px;right:15px;top:0;height:14px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%2296%22 height=%2220%22 viewBox=%220 0 96 20%22%3E%3Cpath d=%22M0 0H96V7Q90 19 82 7Q76 13 70 7Q62 20 52 7Q47 12 42 7Q34 17 26 7Q20 12 14 7Q7 16 0 7Z%22 fill=%22white%22/%3E%3C/svg%3E") left top/auto 14px repeat-x;filter:drop-shadow(0 1.5px 1px rgba(16,24,40,.13));pointer-events:none;z-index:3}\n:host(.fest) .fx::after{content:"";position:absolute;right:42px;top:-3px;width:26px;height:20px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 40 30%22%3E%3Cpath d=%22M19 16C13 6 6 5 1 8c3 2 2 5 5 6-2 2 0 5 3 5 3 1 7 0 10-3z%22 fill=%22%231f7a5c%22/%3E%3Cpath d=%22M21 16c6-10 13-11 18-8-3 2-2 5-5 6 2 2 0 5-3 5-3 1-7 0-10-3z%22 fill=%22%232a9470%22/%3E%3Ccircle cx=%2217%22 cy=%2219%22 r=%223.6%22 fill=%22%23e0304a%22/%3E%3Ccircle cx=%2223%22 cy=%2219%22 r=%223.6%22 fill=%22%23e0304a%22/%3E%3Ccircle cx=%2220%22 cy=%2214.5%22 r=%223.6%22 fill=%22%23f0455e%22/%3E%3C/svg%3E") center/contain no-repeat;pointer-events:none;z-index:4}\n:host(.fest) .fx>.fh{position:relative;margin-bottom:11px}\n:host(.fest) .fx>.fh::after{content:"";position:absolute;left:-2px;right:-2px;bottom:-15px;height:17px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22260%22 height=%2224%22 viewBox=%220 0 260 24%22 preserveAspectRatio=%22none%22%3E%3Cpath d=%22M0 3Q130.0 22 260 3%22 fill=%22none%22 stroke=%22%233a4250%22 stroke-width=%221%22/%3E%3Crect x=%2235.6%22 y=%227.7%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%2237.1%22 cy=%2214.2%22 rx=%223.2%22 ry=%224.3%22 fill=%22%23e8b04a%22/%3E%3Crect x=%2272.8%22 y=%2210.8%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%2274.3%22 cy=%2217.3%22 rx=%223.2%22 ry=%224.3%22 fill=%22%231f7a5c%22/%3E%3Crect x=%22109.9%22 y=%2212.3%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%22111.4%22 cy=%2218.8%22 rx=%223.2%22 ry=%224.3%22 fill=%22%233b8bf6%22/%3E%3Crect x=%22147.1%22 y=%2212.3%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%22148.6%22 cy=%2218.8%22 rx=%223.2%22 ry=%224.3%22 fill=%22%23e0304a%22/%3E%3Crect x=%22184.2%22 y=%2210.8%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%22185.7%22 cy=%2217.3%22 rx=%223.2%22 ry=%224.3%22 fill=%22%23e8b04a%22/%3E%3Crect x=%22221.4%22 y=%227.7%22 width=%223%22 height=%223%22 rx=%221%22 fill=%22%233a4250%22/%3E%3Cellipse cx=%22222.9%22 cy=%2214.2%22 rx=%223.2%22 ry=%224.3%22 fill=%22%231f7a5c%22/%3E%3C/svg%3E") center/100% 100% no-repeat;pointer-events:none}\n:host(.fest) .knob{width:20px;height:20px;margin:-11px 0 0 -10px;border-radius:0;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22%3E%3Cpath d=%22M12 1.8l3 6.5 7 .9-5.200 4.800 1.400 7-6.200-3.500L5.800 21l1.400-7L2 9.200l7-.9z%22 fill=%22%23f2be1a%22 stroke=%22white%22 stroke-width=%221.6%22 stroke-linejoin=%22round%22/%3E%3C/svg%3E") center/contain no-repeat;box-shadow:none;filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.28))}\n:host(.fest) .ends span:first-child::before{content:"⛄ "}\n:host(.fest) .ends span:last-child::after{content:" 🤖"}\n:host(.fest) .btns .prim::before{content:"🎁 "}\n:host(.fest) .who{position:relative}\n:host(.fest) .who::before{content:"";position:absolute;left:-6px;top:-8px;width:17px;height:14px;background:url("data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 48 40%22%3E%3Cpath d=%22M7 30C8 14 20 5 32 7c7 1.2 11 6 13 13l-6 3c-2-5-5-7-9-6 4 4 6 9 6 14z%22 fill=%22%23e0304a%22/%3E%3Cpath d=%22M7 30C8 14 20 5 32 7c-9 2-16 10-17 23z%22 fill=%22%23c2203a%22/%3E%3Crect x=%223%22 y=%2228%22 width=%2236%22 height=%229%22 rx=%224.5%22 fill=%22white%22/%3E%3Ccircle cx=%2243%22 cy=%2222%22 r=%225%22 fill=%22white%22/%3E%3C/svg%3E") center/contain no-repeat;transform:rotate(-16deg);pointer-events:none;z-index:1}\n.lim{display:inline-block;font:500 9.5px var(--ui);margin-left:6px;padding:2px 6px;border-radius:999px;background:color-mix(in srgb,#1f7a5c 16%,transparent);color:#1f7a5c;vertical-align:middle;letter-spacing:0;white-space:nowrap}\n:host([data-theme=dim]) .lim,:host([data-theme=dark]) .lim{color:#5fd0a6}\n.gh{display:flex;align-items:center;gap:5px;font-size:11px;font-weight:500}\n.gh .lim{margin-left:auto}\n.gp{font-size:10px;line-height:14.5px;color:var(--sub);margin:5px 0 9px}\n.gq{background:var(--field);border-radius:11px;padding:9px 11px;font:11.5px/17px -apple-system,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;white-space:pre-wrap;overflow-wrap:anywhere;margin-top:8px;user-select:text}\n.gai{display:flex;align-items:center;gap:4px;margin-top:6px;font-size:10px;line-height:13px;color:#8a5a00;background:#fff4d6;border-radius:8px;padding:5px 7px}\n.gai b{font-weight:600}\n.pn.gc{position:relative}\n.gh>span{min-width:0}\n.vl{all:unset;margin-left:auto;flex:none;display:inline-flex;align-items:center;gap:3.5px;font-size:9.5px;font-weight:500;padding:3px 7px 3px 6px;border-radius:999px;background:var(--field);color:var(--ink);cursor:pointer;white-space:nowrap}\n.vl svg{opacity:.6}\n.vl.on,.vl:focus-visible{box-shadow:0 0 0 2px var(--pri)}\n.vdd{position:absolute;right:10px;top:34px;width:176px;background:var(--panel);border-radius:11px;padding:4px;box-shadow:0 12px 28px -8px rgba(16,24,40,.4),0 0 0 1px rgba(16,24,40,.07);z-index:7}\n.vdd button{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:6px;padding:6px 8px;border-radius:7px;font-size:10.5px;color:var(--ink);cursor:pointer}\n.vdd button:hover,.vdd button.on{background:var(--field)}\n.vdd button:focus-visible{outline:2px solid var(--pri);outline-offset:-2px}\n.vdd small{display:block;font-size:9px;line-height:12px;color:var(--sub);margin-top:1px}\n.vdd>small{padding:3px 8px 5px;margin:0}\n.vdd u{margin-left:auto;text-decoration:none;color:var(--pri);font-weight:700}\n.vdd hr{border:0;border-top:1px solid color-mix(in srgb,var(--ink) 9%,transparent);margin:3px 5px}\n.gw{all:unset;display:block;box-sizing:border-box;width:100%;text-align:center;padding:8px 12px;border-radius:999px;background:#1f7a5c;color:#fff;font-size:11.5px;font-weight:500;cursor:pointer}\n.gw:hover{background:#19684e}\n.gw:focus-visible{outline:2px solid var(--pri);outline-offset:2px}\n.yw{margin-top:7px;padding:0 2px}\n.yw b{display:block;font-size:9px;font-weight:500;color:var(--sub);margin-bottom:1px}\n\n.yw p{margin:0;font-size:9px;line-height:13px;color:var(--sub);padding-left:8px;position:relative}\n.yw p::before{content:"·";position:absolute;left:1px}\n.sh{position:sticky;bottom:0;margin-top:8px;background:var(--panel);border-radius:16px;padding:11px;box-shadow:0 0 0 100vmax rgba(15,16,18,.34),0 -10px 28px -10px rgba(16,24,40,.4);z-index:8}\n.shh{display:flex;align-items:center;justify-content:space-between;font-size:11.5px;font-weight:600;color:var(--ink)}\n.sos{display:flex;gap:7px;margin:8px 0 9px}\n.so{all:unset;position:relative;flex:1;min-width:0;box-sizing:border-box;border-radius:11px;padding:5px 5px 7px;background:var(--field);border:2px solid transparent;cursor:pointer}\n.so.on{border-color:var(--pri);background:color-mix(in srgb,var(--pri) 9%,var(--panel))}\n.so.off{opacity:.5;cursor:not-allowed}\n.so:focus-visible{outline:2px solid var(--pri);outline-offset:2px}\n.so img,.so .ph{display:block;width:100%;aspect-ratio:16/9;border-radius:6px;box-shadow:0 1px 3px rgba(16,24,40,.2);object-fit:cover}\n.so .ph{display:grid;place-items:center;background:linear-gradient(165deg,#2a9470,#14533f);font-size:20px}\n.so b{display:block;font-size:10.5px;font-weight:600;color:var(--ink);margin:6px 2px 1px}\n.so small{display:block;font-size:9px;line-height:12px;color:var(--sub);margin:0 2px}\n.so .ck.un{background:var(--panel);box-shadow:0 0 0 1.5px color-mix(in srgb,var(--ink) 28%,transparent)}\n.prim:disabled{opacity:.5;cursor:not-allowed}\n.so .ck{position:absolute;right:-6px;top:-6px;width:17px;height:17px;border-radius:50%;background:var(--pri);color:#fff;display:grid;place-items:center;font-size:10px;font-weight:700;box-shadow:0 0 0 2px var(--panel)}\n.gbt{display:flex;gap:5.5px;margin-top:8px;flex-wrap:wrap}\n.gbt button{all:unset;display:inline-flex;align-items:center;gap:4px;padding:6.5px 10px;border-radius:999px;background:var(--field);font-size:10.5px;color:var(--ink);cursor:pointer;white-space:nowrap}\n.gbt button.p{background:var(--pri);color:#fff}\n.gbt button:focus-visible{outline:2px solid var(--pri);outline-offset:2px}\n';
    root.innerHTML = `<style>${CSS_TEXT}${FEST_CSS}</style>
<div class="snowfall" aria-hidden="true">${Array.from({ length: 16 }, (_, i) => `<i style="left:${(i * 6.4 + ((i * 37) % 5)) % 100}%;font-size:${9 + ((i * 7) % 9)}px;opacity:${0.45 + ((i * 3) % 5) / 10};animation-duration:${11 + ((i * 5) % 9)}s;animation-delay:-${(i * 2.3) % 17}s">❄</i>`).join("")}</div>
<div class="dock" role="toolbar" aria-label="${esc(T.app)}">
  <button class="fab" aria-label="${esc(T.tip)}">${logo(32)}<span class="bdg" aria-hidden="true"><i></i><span></span></span><span class="spin" aria-hidden="true"></span></button>
  <div class="tip">${logo(26)}<span class="tt">${esc(T.tip)}</span><span class="kbd">${esc(T.fx)}</span></div>
  <button class="gr rs" aria-label="${esc(T.results)}" title="${esc(T.results)}">${ICON.chart}</button>
  <button class="gr cf" aria-label="${esc(T.settings)}" title="${esc(T.settings)}">${ICON.gear}</button>
</div>
<div class="fx panel" role="dialog" aria-label="${esc(T.app)}"></div>
<div class="toast" role="status"></div>`;
    document.documentElement.appendChild(host);
    // 悬浮按钮被页面移除了就放回去
    const ensureHost = () => {
      if (!host.isConnected) document.documentElement.appendChild(host);
    };

    const $ = (s) => root.querySelector(s);
    const dock = $(".dock"), fab = $(".fab"), gear = $(".gr.cf"), resBtn = $(".gr.rs"), panel = $(".panel"), toastEl = $(".toast");

    // ---------- 主题：跟随 X 的浅色 / 暗蓝 / 纯黑 ----------
    function syncTheme() {
      const m = getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g)?.map(Number);
      let theme = "light";
      if (m && m.length >= 3 && (m[3] === undefined || m[3] > 0)) {
        const lum = 0.299 * m[0] + 0.587 * m[1] + 0.114 * m[2];
        if (lum < 128) theme = m[2] > 30 ? "dim" : "dark";
      }
      host.dataset.theme = theme;
      document.documentElement.dataset.xaiTheme = theme;
    }
    syncTheme();
    new MutationObserver(syncTheme).observe(document.body, { attributes: true, attributeFilter: ["style", "class"] });

    // ---------- 悬浮按钮 ----------
    function placeDock() {
      const h = dock.offsetHeight || 128;
      const y = Number.isFinite(S.dockY) ? S.dockY : 0.55;
      const top = Math.max(12, Math.min(innerHeight - h - 12, innerHeight * y - h / 2));
      dock.style.top = top + "px";
      if (panel.classList.contains("show")) {
        panel.style.right = "62px";
        panel.style.top = Math.max(16, Math.min(innerHeight - panel.offsetHeight - 16, top + h / 2 - panel.offsetHeight / 2)) + "px";
      }
    }
    addEventListener("resize", placeDock);

    let drag = null;
    fab.addEventListener("pointerdown", (e) => {
      drag = { y: e.clientY, top: dock.offsetTop, moved: false };
      fab.setPointerCapture(e.pointerId);
    });
    fab.addEventListener("pointermove", (e) => {
      if (!drag) return;
      const dy = e.clientY - drag.y;
      if (Math.abs(dy) > 4) drag.moved = true;
      if (drag.moved) dock.style.top = Math.max(12, Math.min(innerHeight - dock.offsetHeight - 12, drag.top + dy)) + "px";
    });
    fab.addEventListener("pointerup", () => {
      if (drag?.moved) {
        S.dockY = (dock.offsetTop + dock.offsetHeight / 2) / innerHeight;
        save({ dockY: S.dockY });
        placeDock();
      }
      setTimeout(() => (drag = null));
    });
    fab.addEventListener("click", () => {
      if (drag?.moved) return;
      mainAction();
    });
    gear.addEventListener("click", () => togglePanel(!(panel.classList.contains("show") && mode === "cfg"), "cfg"));
    resBtn.addEventListener("click", () => togglePanel(!(panel.classList.contains("show") && mode === "res"), "res"));

    // 点悬浮按钮：没配置过先打开首次使用；否则开始 / 停止
    function mainAction() {
      if (!chrome.runtime?.id) return toast(T.stale); // 插件重新加载后，没刷新的页面上旧脚本已失效
      if (!S.setupDone) return togglePanel(true, "cfg");
      active ? stop() : start();
    }

    // ---------- 设置面板 ----------
    const draft = { key: null, baseUrl: null, customModel: null };
    let vs = { status: "idle", error: null, n: 0 }; // 验证状态
    let openDD = false;
    let openPDD = false; // 服务商下拉
    let showKey = false;

    const dKey = () => (draft.key ?? S.keys[S.provider] ?? "");
    const dBase = () => draft.baseUrl ?? S.baseUrl;
    const dCustomModel = () => draft.customModel ?? S.customModel;
    const dirty = () =>
      (draft.key != null && draft.key !== (S.keys[S.provider] ?? "")) ||
      (S.provider === "custom" && ((draft.baseUrl != null && draft.baseUrl !== S.baseUrl) || (draft.customModel != null && draft.customModel !== S.customModel)));

    // 面板两种内容：res = 这页的检测结果，cfg = 设置
    let mode = "cfg";
    let personaHandle = null;
    const greetLang = new Map(); // handle → "zh" | "en"；没有就是自动
    let glOpen = false;
    let sheet = null; // 分享选择弹层（可多选）：{ on: { rep, greet }, rep: dataURL, greet: dataURL | null }
    function togglePanel(show = !panel.classList.contains("show"), m = mode) {
      mode = m;
      panel.classList.toggle("pw", mode === "persona");
      panel.classList.toggle("show", show);
      dock.classList.toggle("open", show);
      gear.classList.toggle("on", show && mode === "cfg");
      resBtn.classList.toggle("on", show && mode === "res");
      panel.setAttribute("aria-label", mode === "res" ? T.results : mode === "persona" ? T.pName : T.settings);
      if (show) {
        closeNote();
        openDD = false;
        openPDD = !S.setupDone && !S.verified[S.provider];
        drawPanel();
      }
      placeDock();
      repaintPill();
    }
    function openPersona(h) {
      sheet = null;
      glOpen = false;
      personaHandle = h;
      togglePanel(true, "persona");
    }
    const personaOpen = () => (panel.classList.contains("show") && mode === "persona" ? personaHandle : null);
    const refreshPersona = () => personaOpen() && drawPanel();

    // 圣诞限定卡：用 TA 最近帖子的口吻写一句圣诞祝福
    const COPY_IC = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
    const GLOBE_IC = '<svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>';
    const CHEV_IC = '<svg width="8" height="8" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
    function greetCard(h) {
      if (!festive()) return "";
      const me = myHandle() === h.toLowerCase();
      const g = greets.get(h);
      // 语言按钮：自动（中文写中文，其他写英文）/ 中文 / English
      const LN = { zh: "中文", en: "English" };
      const sel = greetLang.get(h);
      const lbl = sel ? LN[sel] : g?.lang ? `${T.gAuto} · ${LN[g.lang]}` : T.gAuto;
      const item = (k, name, desc) => `<button role="menuitemradio" aria-checked="${(sel ?? "auto") === k}" class="${(sel ?? "auto") === k ? "on" : ""}" data-act="glset" data-l="${k}"><span>${esc(name)}${desc ? `<small>${esc(desc)}</small>` : ""}</span>${(sel ?? "auto") === k ? "<u>✓</u>" : ""}</button>`;
      const lang = llmReady() && g?.status !== "wait" ? `<button class="vl${glOpen ? " on" : ""}" data-act="glang" aria-haspopup="menu" aria-expanded="${glOpen}" aria-label="${esc(T.gLangAria)}">${GLOBE_IC}${esc(lbl)}${CHEV_IC}</button>${glOpen ? `<div class="vdd" role="menu">${item("auto", T.gAuto, T.gAutoD)}<hr>${item("zh", LN.zh)}${item("en", LN.en)}<hr><small>${esc(T.gLangNote)}</small></div>` : ""}` : "";
      const hd = `<div class="gh"><span>🎄 ${esc(me ? T.gTitleMe : T.gTitle)}</span>${lang}</div>`;
      if (!llmReady()) return `<div class="pn gc">${hd}<p class="gp">${esc(T.gNeedLlm)}</p><button class="sbtn" data-act="gfix">${esc(T.gSetup)}</button></div>`;
      if (!g) return `<div class="pn gc">${hd}<p class="gp">${esc(me ? T.gPMe : T.gP)}</p><button class="gw" data-act="gwrite">🎁 ${esc(T.gGo)}</button></div>`;
      if (g.status === "wait") return `<div class="pn gc">${hd}<div class="msg n" style="margin-top:8px">${esc(me ? T.gWaitMe : T.gWait)}</div><div class="sk"></div><div class="sk" style="width:86%"></div><div class="sk" style="width:60%"></div></div>`;
      if (g.status === "err") return `<div class="pn gc">${hd}<div class="msg e" style="margin:8px 0">${ICON.err}<span>${esc(g.code === "few" ? T.gFew : g.code && T.err[g.code] && typeof T.err[g.code] === "string" ? T.err[g.code] : T.gErr)}</span></div>${g.code === "few" ? "" : `<button class="sbtn" data-act="gwrite">${esc(T.retry)}</button>`}</div>`;
      const why = g.why?.length ? `<div class="yw"><b>${esc(me ? T.gWhyMe : T.gWhy)}</b>${g.why.map((w) => `<p>${esc(w)}</p>`).join("")}</div>` : "";
      return `<div class="pn gc">${hd}<div class="gq">${esc(g.text)}</div><div class="gai">🤖 <b>${esc(T.gAi)}</b>· ${esc(me ? T.gAiMe : T.gAiThem)}</div>${why}<div class="gbt">${me ? `<button class="p" data-act="gpost">${esc(T.gPost)}</button>` : ""}<button data-act="gcopy">${COPY_IC}${esc(T.gCopy)}</button><button data-act="gwrite">${esc(T.gAgain)}</button></div></div>`;
    }
    // 分享选择弹层：两张真实缩略图 + 名字 + 一句说明
    function sheetHtml() {
      if (!sheet) return "";
      const opt = (k, name, desc, src, off) =>
        `<button class="so${sheet.on[k] ? " on" : ""}${off ? " off" : ""}" data-act="shsel" data-t="${k}" role="checkbox" aria-checked="${!!sheet.on[k]}"${off ? " disabled" : ""}>${off ? "" : `<span class="ck${sheet.on[k] ? "" : " un"}">${sheet.on[k] ? "✓" : ""}</span>`}${src ? `<img src="${src}" alt="">` : '<span class="ph">🎄</span>'}<b>${esc(name)}</b><small>${esc(desc)}</small></button>`;
      const n = (sheet.on.rep ? 1 : 0) + (sheet.on.greet ? 1 : 0);
      const lbl = n === 2 ? T.shSaveN(2) : sheet.on.greet ? T.shSaveGreet : sheet.on.rep ? T.shSaveRep : T.shNone;
      return `<div class="sh" role="dialog" aria-label="${esc(T.shPick)}"><div class="shh"><b>${esc(T.shPick)}</b><button class="cb" data-act="shx" aria-label="${esc(T.close)}">${ICON.x}</button></div><div class="sos" role="group">${opt("rep", T.shRep, T.shRepD, sheet.rep)}${opt("greet", T.shGreet, sheet.greet ? T.shGreetD : T.shGreetOff, sheet.greet, !sheet.greet)}</div><button class="prim" data-act="shsave" style="width:100%;box-sizing:border-box"${n ? "" : " disabled"}>${esc(lbl)}</button></div>`;
    }
    const thumbOf = (c) => {
      const t = document.createElement("canvas");
      t.width = 480;
      t.height = 270;
      t.getContext("2d").drawImage(c, 0, 0, 480, 270);
      return t.toDataURL("image/jpeg", 0.85);
    };
    async function openSheet(h) {
      const p = personas.get(h);
      if (p?.status !== "done") return;
      const g = greets.get(h);
      const me = myHandle() === h.toLowerCase();
      const [rc, gc] = await Promise.all([drawShare(h, p), g?.status === "done" ? drawGreeting(h, p, g.text, me, g.why) : null]);
      if (personaHandle !== h) return;
      sheet = { on: { rep: true, greet: !!gc }, rep: thumbOf(rc), greet: gc ? thumbOf(gc) : null }; // 写过祝福就默认两张都选
      refreshPersona();
    }
    async function writeGreeting(h) {
      const p = personas.get(h);
      if (!p?.posts || greets.get(h)?.status === "wait") return;
      const prev = greets.get(h)?.text;
      greets.set(h, { status: "wait" });
      refreshPersona();
      let r = null;
      try {
        r = await chrome.runtime.sendMessage({ type: "greeting", handle: h, name: p.name, posts: p.posts, avoid: prev, lang: greetLang.get(h) ?? "auto" });
      } catch (e) {
        console.warn("[AI score]", e);
      }
      greets.set(h, r?.text ? { status: "done", text: r.text, why: Array.isArray(r.why) ? r.why : [], lang: r.lang === "zh" || r.lang === "en" ? r.lang : null, model: r.model } : { status: "err", code: r?.error?.code });
      refreshPersona();
    }
    async function copyText(text) {
      try {
        await navigator.clipboard.writeText(text);
      } catch {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.cssText = "position:fixed;opacity:0";
        document.body.append(ta);
        ta.select();
        document.execCommand("copy");
        ta.remove();
      }
    }

    function personaView() {
      const h = personaHandle;
      const p = personas.get(h) ?? { status: "wait", name: h };
      const done = p.status === "done";
      const hd = `<div class="fh">${logo(36)}<b>${esc(T.pName)}</b><span class="sp"></span><button class="cb" data-act="close" aria-label="${esc(T.close)}">${ICON.x}</button></div>`;
      const who = `<div class="who">${p.avatar ? `<img class="a" src="${esc(p.avatar)}" alt="">` : `<span class="a"></span>`}<div><b>${esc(p.name)}</b><small>@${esc(h)}</small></div>${done ? `<span class="tg">${esc(T.pNear(p.n))}</span>` : ""}</div>`;
      if (p.status === "wait")
        return `${hd}<div class="pn">${who}<div class="msg n" style="margin-top:11px">${esc(p.n ? T.pReadingN(p.n) : T.pReading)}</div><div class="sk" style="height:21px;width:50%;margin-top:10px"></div><div class="sk"></div><div class="sk" style="width:70%"></div></div><div class="pn"><div class="sk" style="margin-top:0"></div><div class="sk"></div><div class="sk" style="width:60%"></div></div>`;
      if (p.status === "few" || p.status === "err") {
        const few = p.status === "few";
        return `${hd}<div class="pn"><div class="empty"><div class="ic"${few ? "" : ' style="color:var(--t4)"'}>${few ? ICON.short : ICON.err}</div><b>${esc(few ? T.pFew : T.pErr)}</b><p>${esc(few ? T.pFewP : T.pErrP)}</p></div></div><button class="prim" data-act="pretry">${esc(T.pRetry)}</button>`;
      }
      const r = p.result;
      const lv = lvOf(r.score);
      const [title, desc] = T.titles[lv];
      const tags = r.tags.filter((t) => T.tags[t]).map((t) => `<span class="tg2" style="--tc:${TAG_META[t][1]}"><u>${TAG_META[t][0]}</u>${esc(T.tags[t])}</span>`).join("");
      let mid = "";
      if (tags) mid += `<div class="lb"><span>${esc(T.pTags)}</span></div><div class="tags">${tags}</div>`;
      if (r.roast) mid += `<div class="lb"${tags ? ' style="margin-top:12.5px"' : ""}><span>${esc(T.pRoast)}</span></div><p class="roast">${esc(r.roast)}</p>`;
      const by = r.source === "llm" ? T.pBy(prettyModel(r.model)) : T.pByLocal;
      return `${hd}<div class="pn">${who}<div class="vrd"><div><div class="ttl" style="color:var(--t${lv})">${esc(title)}</div><div class="sub">${esc(desc)}</div></div><div class="pbig">${r.score}<small>${esc(T.pAvg)}</small></div></div><div class="trk"><span class="knob" style="left:${r.score}%;--kc:var(--s${lv})"></span></div></div>
${mid ? `<div class="pn">${mid}</div>` : ""}<div class="pn">${labelHtml(r, p.n)}</div>${greetCard(h)}
<div class="btns"><button class="prim" data-act="pshare">${esc(T.pShare)}</button><button class="ghost" data-act="pretry">${esc(T.pAgain)}</button></div><div class="ff"><span>${esc(by)}</span></div>${sheetHtml()}`;
    }

    // 「本地规则」和各家大模型放在同一个下拉列表里
    const LOCAL_IC = '<span class="pv"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/></svg></span>';
    function provSel(p, tagText) {
      const local = S.backend === "local";
      const P = PROV[p];
      let h = `<button class="sel${openPDD ? " open" : ""}" data-act="pdd" aria-haspopup="listbox" aria-expanded="${openPDD}">${local ? LOCAL_IC : pvIcon(p)}<span>${esc(local ? T.tabLocal : P.name)}</span><span class="tag">${esc(local ? T.localTag : tagText ?? P.org)}</span><span class="sp"></span>${ICON.chev}</button>`;
      if (openPDD)
        h += `<div class="dd pdd" role="listbox">${PROVIDERS.map((x) => `<button role="option" data-act="choose" data-p="${x.id}" class="${!local && x.id === p ? "on" : ""}" aria-selected="${!local && x.id === p}">${pvIcon(x.id)}<b>${esc(x.name)}</b><i class="o">${esc(x.org)}</i></button>`).join("")}<hr><button role="option" data-act="choose" data-p="local" class="${local ? "on" : ""}" aria-selected="${local}">${LOCAL_IC}<b>${esc(T.tabLocal)}</b><i class="o">${esc(T.localTag)}</i></button></div>`;
      return h;
    }
    const pvIcon = (p) => `<span class="pv">${LOGOS[p] ?? ""}</span>`;
    const head = (t = T.app) => `<div class="fh">${logo(36)}<b>${esc(t)}</b><span class="sp"></span><button class="cb" data-act="close" aria-label="${esc(T.close)}">${ICON.x}</button></div>`;
    const errText = (e) => {
      if (!e) return "";
      const f = T.err[e.code] ?? T.err.api;
      if (e.code === "credit") return f(e.status);
      if (e.code === "perm") return f(e.origin);
      if (e.code === "api") return f(e.message);
      return typeof f === "function" ? f() : f;
    };

    function scoredList() {
      return [...results.entries()].filter(([id, r]) => r.score != null && !r.provisional && byId.get(id)?.isConnected);
    }

    function statusBar() {
      const list = scoredList();
      const total = list.length + pending.size;
      if (runErr && active) {
        const title = T.failBar[runErr.code] ?? T.failBar.other;
        return `<div class="blk bad"><span class="pulse"></span><div class="t">${esc(title)}<br><span>${esc(T.failSub)}</span></div><button class="sbtn" data-act="fix">${esc(T.fix)}</button></div>`;
      }
      if (!active) return "";
      if (pending.size || inflight) {
        const pct = total ? Math.round((list.length / total) * 100) : 0;
        return `<div class="blk"><span class="pulse"></span><div class="t">${esc(T.runningN(list.length, total))}<div class="prog"><i style="width:${pct}%"></i></div></div><button class="sbtn" data-act="stop">${esc(T.stop)}</button></div>`;
      }
      if (!list.length) return `<div class="blk"><span class="pulse"></span><div class="t">${esc(T.running)}<br><span>${esc(T.waiting)}</span></div><button class="sbtn" data-act="stop">${esc(T.stop)}</button></div>`;
      const avg = Math.round(list.reduce((a, [, r]) => a + r.score, 0) / list.length);
      const hi = list.filter(([, r]) => r.score >= 80).length;
      return `<div class="blk done"><span class="pulse"></span><div class="t">${esc(T.done)}<br><span>${esc(T.doneSub(list.length, avg, hi))}</span></div><button class="sbtn" data-act="rescan">${esc(T.rescan)}</button></div>`;
    }

    function overview() {
      const list = scoredList();
      if (!active || !list.length) return "";
      const bins = [0, 0, 0, 0, 0];
      for (const [, r] of list) bins[lvOf(r.score)]++;
      const m = Math.max(...bins, 1);
      const bars = bins.map((v, i) => `<i style="height:${Math.max(4, Math.round((v / m) * 31))}px;background:var(--s${i});${v ? "" : "opacity:.25"}"></i>`).join("");
      let html = `<div class="pn"><div class="lb"><span>${esc(T.dist)}</span><span style="font-size:10px;color:var(--sub)">${esc(T.scored(list.length))}</span></div><div class="dist">${bars}</div><div class="ends"><span>${esc(T.human)}</span><span>${esc(T.ai)}</span></div></div>`;
      if (!pending.size && !inflight) {
        const top = list.sort((a, b) => b[1].score - a[1].score).slice(0, 3);
        html += `<div class="pn" style="padding:5.5px 11px"><div class="lb" style="margin:4px 0 2px"><span>${esc(T.top)}</span><span style="font-size:10px;color:var(--sub)">${esc(T.jump)}</span></div>${top
          .map(([id, r]) => {
            const who = authorOf(byId.get(id));
            return `<button class="toprow" data-act="jump" data-id="${id}"><span class="who">${esc(who.name)} <span>${esc(who.handle)}</span></span><span class="mchip"><span class="d8" style="background:var(--s${lvOf(r.score)})"></span>${esc(T.score)} <b>${r.score}</b></span></button>`;
          })
          .join("")}</div>`;
      }
      return html;
    }

    function authorOf(el) {
      const a = el?.closest(POST_ANY);
      const box = a?.querySelector('[data-testid="User-Name"]');
      const txt = (box?.innerText ?? "").split("\n").map((s) => s.trim()).filter(Boolean);
      let handle = txt.find((s) => s.startsWith("@")) ?? "";
      let name = txt.find((s) => !s.startsWith("@") && s !== "·");
      if (!box && a) {
        // 新版 X：没有名字行的标记，取帖子里第一个「@某某」和指向同一个主页的名字链接
        handle = [...a.querySelectorAll("a, span")].find((x) => !x.children.length && /^@\w{1,15}$/.test(x.textContent.trim()))?.textContent.trim() ?? "";
        name = handle && [...a.querySelectorAll(`a[href="/${handle.slice(1)}" i]`)].map((l) => l.innerText.trim().split("\n")[0]).find((t) => t && !t.startsWith("@"));
      }
      name ??= (el?.innerText ?? "").slice(0, 24);
      return { name, handle };
    }

    function cfgCard() {
      const p = S.provider;
      const P = PROV[p];
      const key = dKey();
      const verified = !!S.verified[p] && !dirty();
      const fcls = vs.status === "err" ? " err" : verified && vs.status === "ok" ? " ok" : "";
      let msg = "";
      if (vs.status === "err") {
        msg = `<div class="msg e">${ICON.err}<span>${esc(errText(vs.error))}</span>${vs.error?.code === "perm" ? `<button class="sbtn" data-act="perm">${esc(T.err.permBtn)}</button>` : ""}</div>`;
      } else if (vs.status === "ok" && verified) msg = `<div class="msg g">${ICON.ok}<span>${esc(T.connected(vs.n))}</span></div>`;
      let h = `<div class="pn"><div class="lb"><span>${esc(T.provider)}</span></div>${provSel(p)}`;
      if (p === "custom") {
        h += `<div class="lb"><span>${esc(T.baseUrl)}</span></div><div class="fld plain"><input data-f="baseUrl" value="${esc(dBase())}" placeholder="https://api.example.com/v1" spellcheck="false" autocomplete="off" aria-label="${esc(T.baseUrl)}"></div>`;
      }
      h += `<div class="lb"><span>${esc(T.apiKey)}</span>${P.keyUrl ? `<button data-act="getkey">${esc(T.getKey)}</button>` : ""}</div>
<div class="fld${fcls}"><span class="ki">${ICON.key}</span><input data-f="key" type="text" name="xai-api-token" class="${showKey ? "" : "mask"}" value="${esc(key)}" placeholder="${esc(T.keyPh)}" spellcheck="false" autocomplete="off" autocapitalize="off" data-1p-ignore data-lpignore="true" data-bwignore data-form-type="other" aria-label="${esc(T.apiKey)}"><button class="eye" data-act="eye" aria-label="${esc(T.apiKey)}">${ICON.eye}</button></div>${msg}`;
      if (p === "custom") {
        h += `<div class="lb"><span>${esc(T.modelName)}</span></div><div class="fld plain"><input data-f="customModel" value="${esc(dCustomModel())}" placeholder="${esc(T.modelPh)}" spellcheck="false" autocomplete="off" aria-label="${esc(T.modelName)}"></div><div class="msg n">${esc(T.customHint)}</div>`;
      } else {
        const list = S.modelLists[p] ?? [];
        const cur = S.models[p] || (list.find((m) => m.id === P.defaultModel)?.id ?? list[0]?.id ?? "");
        if (verified && list.length) {
          h += `<div class="lb"><span>${esc(T.model)}</span></div><button class="sel" data-act="dd"><span class="nm">${esc(cur)}</span>${MODEL_TAG(cur) ? `<span class="tag">${esc(MODEL_TAG(cur))}</span>` : ""}<span class="sp"></span>${ICON.chev}</button>`;
          if (openDD) h += `<div class="dd" role="listbox">${list.map((m) => `<button role="option" data-act="model" data-id="${esc(m.id)}" class="${m.id === cur ? "on" : ""}" aria-selected="${m.id === cur}">${esc(m.id)}<span>${esc(MODEL_TAG(m.id))}</span></button>`).join("")}</div>`;
        } else {
          h += `<div class="lb"><span>${esc(T.model)}</span></div><div class="sel dis" aria-disabled="true"><span class="nm">${esc(verified ? cur || "—" : T.modelsAfter)}</span><span class="sp"></span>${ICON.chev}</div>`;
        }
      }
      h += `<div class="safe">${ICON.lock}<span>${esc(T.safe)}</span></div></div>`;
      return h;
    }

    function switches() {
      const sw = (k, label) => `<div class="rw"><span>${esc(label)}</span><button class="sw" role="switch" aria-checked="${!!S[k]}" data-act="sw" data-k="${k}" aria-label="${esc(label)}"></button></div>`;
      return `<div class="pn" style="padding:5.5px 11px">${sw("showHighlights", T.hl)}${sw("foldHigh", T.fold)}${sw("autoStart", T.auto)}${inSeason() ? sw("holiday", "🎄 " + T.hol) + (S.holiday !== false ? sw("snow", "❄️ " + T.snow) : "") : ""}</div>`;
    }

    function primary() {
      if (S.backend === "llm") {
        if (vs.status === "verifying") return `<button class="prim" disabled><span class="sp2"></span>${esc(T.verifying)}</button>`;
        const needVerify = dirty() || !S.verified[S.provider];
        if (needVerify) {
          const can = S.provider === "custom" ? !!dBase().trim() && !!dCustomModel().trim() : !!dKey().trim();
          return `<button class="prim" data-act="verify"${can ? "" : " disabled"}>${esc(vs.status === "err" ? T.verifyAgain : T.saveVerify)}</button>`;
        }
      }
      return `<button class="prim" data-act="run">${esc(active ? T.rescanPage : T.startPage)}</button>`;
    }

    function footer() {
      return `<div class="fb"><span class="sp"></span><span>${esc(T.stats(S.stats?.analyzed ?? 0))} · </span><button class="lnk" data-act="clear">${esc(T.clear)}</button></div><div class="fb" style="padding-top:0"><span class="sp"></span><button class="lnk" data-act="diag">${esc(T.diag)}</button></div>`;
    }

    function drawPanel() {
      if (!panel.classList.contains("show")) return;
      const focused = root.activeElement?.dataset?.f;
      const caret = focused ? root.activeElement.selectionStart : null;
      const scroll = panel.scrollTop;
      let h;
      {
        const tabs = `<div class="tabs" role="tablist"><button role="tab" data-act="tab" data-b="llm" class="${S.backend === "llm" ? "on" : ""}" aria-selected="${S.backend === "llm"}">${esc(T.tabLlm)}</button><button role="tab" data-act="tab" data-b="local" class="${S.backend === "local" ? "on" : ""}" aria-selected="${S.backend === "local"}">${esc(T.tabLocal)}</button></div>`;
        const body = S.backend === "llm" ? cfgCard() : `<div class="pn"><div class="lb"><span>${esc(T.provider)}</span></div>${provSel(S.provider)}<div class="msg n" style="margin:8px 0 0">${esc(T.localCard)}</div></div>`;
        if (mode === "persona") h = personaView();
        else if (mode === "res") {
          const bar = statusBar();
          const ov = overview();
          h = !pageAllowed() ? `${head(T.results)}<div class="pn"><div class="empty"><div class="ic">${ICON.chart.replace(/14/g, "17")}</div><b>${esc(T.pageOff)}</b><p>${esc(T.pageOffP)}</p></div></div>` : bar || ov ? `${head(T.results)}${bar}${ov}` : `${head(T.results)}<div class="pn"><div class="empty"><div class="ic">${ICON.chart.replace(/14/g, "17")}</div><b>${esc(T.resEmpty)}</b><p>${esc(T.resEmptyP)}</p></div></div><button class="prim" data-act="run">${esc(T.startPage)}</button>`;
        } else h = `${head(T.settings)}${body}${switches()}${primary()}${footer()}`;
      }
      panel.innerHTML = h;
      panel.scrollTop = scroll;
      if (focused) {
        const inp = panel.querySelector(`[data-f="${focused}"]`);
        if (inp) {
          inp.focus();
          try {
            inp.setSelectionRange(caret, caret);
          } catch {}
        }
      }
      placeDock();
    }

    panel.addEventListener("input", (e) => {
      const f = e.target.dataset?.f;
      if (!f) return;
      draft[f] = e.target.value;
      if (vs.status !== "verifying") vs = { status: "idle", error: null, n: 0 };
      // 只刷新按钮和输入框状态，不重画整个面板
      const btn = panel.querySelector(".prim");
      if (btn) btn.outerHTML = primary();
      panel.querySelectorAll(".fld").forEach((n) => n.classList.remove("err", "ok"));
      panel.querySelector(".msg.e, .msg.g")?.remove();
    });
    panel.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.dataset?.f) panel.querySelector('[data-act="verify"]')?.click();
    });

    panel.addEventListener("click", async (e) => {
      const t = e.target.closest("[data-act]");
      if (!t || t.disabled) return;
      const act = t.dataset.act;
      if (act === "close") return togglePanel(false);
      if (act === "pdd") {
        openPDD = !openPDD;
        openDD = false;
        return drawPanel();
      }
      if (act === "choose") {
        openPDD = false;
        if (t.dataset.p === "local") {
          // 选本地规则就算完成首次设置，直接能用
          await save({ backend: "local", setupDone: true });
          return drawPanel();
        }
        if (S.backend !== "llm") await save({ backend: "llm" });
        if (t.dataset.p !== S.provider) await selectProvider(t.dataset.p);
        drawPanel();
        if (!S.verified[S.provider]) panel.querySelector('[data-f="key"], [data-f="baseUrl"]')?.focus();
        return;
      }
      if (act === "tab") {
        // 选本地规则就算完成首次设置，直接能用
        await save(t.dataset.b === "local" ? { backend: "local", setupDone: true } : { backend: t.dataset.b });
        return;
      }
      if (act === "eye") {
        showKey = !showKey;
        return drawPanel();
      }
      if (act === "getkey") return chrome.runtime.sendMessage({ type: "openUrl", url: PROV[S.provider].keyUrl });
      if (act === "dd") {
        openDD = !openDD;
        openPDD = false;
        return drawPanel();
      }
      if (act === "model") {
        openDD = false;
        await save({ models: { ...S.models, [S.provider]: t.dataset.id } });
        return;
      }
      if (act === "verify") return verify();
      if (act === "perm") return chrome.runtime.sendMessage({ type: "openPerm", origin: vs.error?.origin });
      if (act === "sw") {
        await save({ [t.dataset.k]: !S[t.dataset.k] });
        return;
      }
      if (act === "run" || act === "rescan") {
        restart();
        return;
      }
      if (act === "stop") return stop();
      if (act === "pretry") return runPersona(personaHandle, true);
      if (act === "pshare") return festive() ? openSheet(personaHandle) : shareImage(personaHandle);
      if (act === "shx") {
        sheet = null;
        return refreshPersona();
      }
      if (act === "shsel") {
        const k = t.dataset.t === "greet" ? "greet" : "rep";
        if (sheet && (k === "rep" || sheet.greet)) sheet.on[k] = !sheet.on[k];
        return refreshPersona();
      }
      if (act === "shsave") {
        const on = sheet?.on ?? {};
        const h = personaHandle, p = personas.get(h), g = greets.get(h);
        const jobs = [];
        if (on.rep && p?.status === "done") jobs.push([() => drawShare(h, p), `ai-score-${h}.png`]);
        if (on.greet && g?.status === "done") jobs.push([() => drawGreeting(h, p, g.text, myHandle() === h.toLowerCase(), g.why), `xmas-greeting-${h}.png`]);
        if (!jobs.length) return;
        sheet = null;
        refreshPersona();
        // 一张：保存并复制到剪贴板。两张：都下载，剪贴板一次只能放一张，所以不复制
        if (jobs.length === 1) return saveCanvas(await jobs[0][0](), jobs[0][1]);
        for (const [draw, name] of jobs) {
          await saveCanvas(await draw(), name, { copy: false, quiet: true });
          await new Promise((r) => setTimeout(r, 350));
        }
        return toast(T.shSavedN(jobs.length));
      }
      if (act === "glang") {
        glOpen = !glOpen;
        return refreshPersona();
      }
      if (act === "glset") {
        const l = t.dataset.l, h = personaHandle, before = greetLang.get(h) ?? "auto";
        glOpen = false;
        if (l === "zh" || l === "en") greetLang.set(h, l);
        else greetLang.delete(h);
        // 已经写过祝福的，换语言就重新写一条
        if (before !== l && greets.get(h)?.status === "done") return writeGreeting(h);
        return refreshPersona();
      }
      if (act === "gfix") return togglePanel(true, "cfg");
      if (act === "gwrite") return writeGreeting(personaHandle);
      if (act === "gcopy" || act === "gpost") {
        const g = greets.get(personaHandle);
        if (g?.status !== "done") return;
        const me = myHandle() === personaHandle.toLowerCase();
        if (act === "gpost") return chrome.runtime.sendMessage({ type: "openUrl", url: "https://x.com/intent/post?text=" + encodeURIComponent(g.text) });
        // 复制别人的：末尾带上「AI 模仿」说明，避免被当成本人原话
        await copyText(me ? g.text : `${g.text}\n\n${T.gNote(personaHandle)}`);
        return toast(T.gCopied);
      }
      if (act === "fix") {
        togglePanel(true, "cfg");
        vs = { status: "err", error: runErr, n: 0 };
        runErr = null;
        if (S.backend !== "llm") await save({ backend: "llm" });
        drawPanel();
        panel.querySelector('[data-f="key"]')?.focus();
        return;
      }
      if (act === "jump") {
        const el = byId.get(t.dataset.id);
        el?.scrollIntoView({ behavior: "smooth", block: "center" });
        return;
      }
      if (act === "diag") {
        const text = diag();
        console.info("[AI score] diagnostics\n" + text);
        try {
          await navigator.clipboard.writeText(text);
        } catch {
          const ta = document.createElement("textarea");
          ta.value = text;
          ta.style.cssText = "position:fixed;opacity:0";
          document.body.append(ta);
          ta.select();
          document.execCommand("copy");
          ta.remove();
        }
        return toast(T.diagOk);
      }
      if (act === "clear") {
        await chrome.runtime.sendMessage({ type: "clearCache" });
        if (active) restart();
        toast(T.cleared);
      }
    });

    async function selectProvider(p) {
      draft.key = draft.baseUrl = draft.customModel = null;
      vs = { status: S.verified[p] ? "ok" : "idle", error: null, n: (S.modelLists[p] ?? []).length };
      openDD = openPDD = false;
      showKey = false;
      await save({ provider: p, backend: "llm" });
      S.provider = p;
    }

    async function verify() {
      const p = S.provider;
      const key = dKey().trim();
      const baseUrl = dBase().trim();
      const customModel = dCustomModel().trim();
      vs = { status: "verifying", error: null, n: 0 };
      drawPanel();
      let r;
      try {
        r = await chrome.runtime.sendMessage({ type: "verify", provider: p, key, baseUrl });
      } catch (e) {
        r = { ok: false, error: { code: "api", message: String(e?.message ?? e) } };
      }
      if (!r?.ok) {
        vs = { status: "err", error: r?.error ?? { code: "api" }, n: 0 };
        await save({ verified: { ...S.verified, [p]: false } });
        return drawPanel();
      }
      const models = r.models ?? [];
      const P = PROV[p];
      const prev = S.models[p];
      const pick = models.some((m) => m.id === prev) ? prev : models.find((m) => m.id === P.defaultModel)?.id ?? models[0]?.id ?? prev ?? "";
      const upd = {
        keys: { ...S.keys, [p]: key },
        verified: { ...S.verified, [p]: true },
        modelLists: { ...S.modelLists, [p]: models.slice(0, 200) },
        models: { ...S.models, [p]: pick },
        backend: "llm",
        setupDone: true,
      };
      if (p === "custom") Object.assign(upd, { baseUrl, customModel });
      draft.key = draft.baseUrl = draft.customModel = null;
      vs = { status: "ok", error: null, n: models.length };
      runErr = null;
      await save(upd);
    }

    // ---------- 点外面关闭、快捷键 ----------
    document.addEventListener(
      "pointerdown",
      (e) => {
        if (e.composedPath().includes(host)) return;
        if (panel.classList.contains("show")) togglePanel(false);
        if (note && !e.target.closest?.(".xai-chip")) closeNote();
      },
      true
    );
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        if (panel.classList.contains("show")) togglePanel(false);
        closeNote();
      }
      if (e.altKey && e.shiftKey && e.code === "KeyA") {
        e.preventDefault();
        mainAction();
      }
    });

    // ---------- 悬浮按钮的状态 ----------
    let drawT = 0;
    function update() {
      const fest = festive();
      host.classList.toggle("fest", fest);
      host.classList.toggle("snow", fest && S.snow !== false);
      if (fest) document.documentElement.dataset.xaiFest = "1";
      else delete document.documentElement.dataset.xaiFest;
      const list = scoredList();
      const avg = list.length ? Math.round(list.reduce((a, [, r]) => a + r.score, 0) / list.length) : null;
      const bdg = $(".bdg");
      bdg.classList.toggle("show", active && avg != null);
      if (avg != null) {
        bdg.querySelector("i").style.background = `var(--s${lvOf(avg)})`;
        bdg.querySelector("span").textContent = avg;
      }
      dock.classList.toggle("busy", active && (pending.size > 0 || inflight > 0));
      const tip = active ? T.tipStop : T.tip;
      $(".tt").textContent = tip;
      fab.setAttribute("aria-label", avg != null ? `${T.score} ${avg} · ${tip}` : tip);
      fab.setAttribute("aria-pressed", String(active));
      if (panel.classList.contains("show") && !drawT) {
        // 合并频繁的刷新，避免输入时面板闪烁
        drawT = setTimeout(() => {
          drawT = 0;
          const typing = root.activeElement?.dataset?.f;
          if (!typing) drawPanel();
        }, 120);
      }
      placeDock();
    }

    let toastTimer;
    function toast(msg) {
      toastEl.textContent = msg;
      toastEl.classList.add("show");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toastEl.classList.remove("show"), 2600);
    }

    // ---------- 批注卡片 ----------
    let note = null, noteId = null, noteAnchor = null;

    function noteBody(id) {
      const el = byId.get(id);
      const info = el && state.get(el);
      const r = results.get(id);
      const hd = (refresh) =>
        `<div class="fh">${logo(32)}<b>${esc(T.score)}</b><span class="sp"></span>${refresh ? `<button class="cb" data-act="recheck" aria-label="${esc(T.recheck)}" title="${esc(T.recheck)}">${ICON.refresh}</button>` : ""}<button class="cb" data-act="close" aria-label="${esc(T.close)}">${ICON.x}</button></div>`;
      if (info?.short)
        return `${hd(false)}<div class="pn"><div class="empty"><div class="ic">${ICON.short}</div><b>${esc(T.short)}</b><p>${esc(T.shortP)}</p></div></div>`;
      if (!r)
        return `${hd(false)}<div class="pn"><div class="vd"><span class="sk" style="width:45px;height:39px;border-radius:8.5px;margin:0"></span><div class="vt"><small>${esc(T.checking)}</small><span class="sk" style="width:84px;margin:0"></span></div></div><div class="trk" style="background:var(--field)"></div><div class="sk"></div><div class="sk" style="width:70%"></div></div>`;
      if (r.failed)
        return `${hd(false)}<div class="pn"><div class="empty"><div class="ic" style="color:var(--t4)">${ICON.err}</div><b>${esc(T.failed)}</b><p>${esc(T.failedP)}</p></div></div><div class="fb" style="justify-content:center;padding-bottom:4px"><button class="sbtn" data-act="recheck">${esc(T.retry)}</button></div>`;
      const lv = lvOf(r.score);
      const isLocal = r.source === "local";
      const evs = (r.evidence ?? []).filter((e) => e.why || e.quote);
      const pill = `<span class="pill" style="background:color-mix(in srgb,var(--s${lv}) ${lv === 2 ? 18 : 12}%,transparent);color:var(--t${lv})">${esc(T.verdict[lv])}</span>`;
      let h = `${hd(true)}<div class="pn"><div class="vd"><span class="big">${r.score}</span><div class="vt"><small>${esc(T.kind[info?.kind] ?? T.kind.post)}${isLocal ? ` <span class="tag">${esc(T.local)}</span>` : ""}</small>${pill}</div></div>
<div class="trk"><span class="knob" style="left:${Math.max(2, Math.min(98, r.score))}%;--kc:var(--s${lv})"></span></div><div class="ends"><span>${esc(T.human)}</span><span>${esc(T.ai)}</span></div>
<p class="sum">${esc(isLocal && !evs.length ? T.localNote : r.reason)}</p></div>`;
      if (evs.length)
        h += `<ul class="evs">${evs.map((e, i) => `<li ${e._range ? `data-i="${i}"` : ""}>${e.quote ? `<q>${esc(e.quote)}</q>` : ""}<small>${esc(e.why)}</small></li>`).join("")}</ul>`;
      const canLlm = isLocal && S.verified[S.provider] && S.backend === "llm";
      h += `<div class="ff"><span>${esc(isLocal ? T.judgedLocal : T.judged(prettyModel(r.model)))}</span></div>`;
      if (canLlm && r.error) h += `<button class="prim" data-act="recheck" style="padding:9px 0;font-size:11.5px">${esc(T.useLlm)}</button>`;
      return h;
    }

    function prettyModel(m = "") {
      const c = m.match(/^claude-(opus|sonnet|haiku)-(\d+)-(\d+)/);
      if (c) return `Claude ${c[1][0].toUpperCase() + c[1].slice(1)} ${c[2]}.${c[3]}`;
      return m || "AI";
    }

    function openNote(id, anchor) {
      if (noteId === id && note) return closeNote();
      closeNote();
      noteId = id;
      noteAnchor = anchor;
      note = document.createElement("div");
      note.className = "fx note";
      note.setAttribute("role", "dialog");
      root.appendChild(note);
      note.addEventListener("click", (e) => {
        const t = e.target.closest("[data-act]");
        if (!t) return;
        if (t.dataset.act === "close") closeNote();
        if (t.dataset.act === "recheck") recheck(noteId);
      });
      note.addEventListener("pointerover", (e) => {
        const li = e.target.closest("li[data-i]");
        hlF?.clear();
        note.querySelectorAll("li.on").forEach((n) => n.classList.remove("on"));
        if (!li) return;
        const rg = results.get(noteId)?.evidence?.[+li.dataset.i]?._range;
        if (rg) {
          hlF?.add(rg);
          li.classList.add("on");
        }
      });
      note.addEventListener("pointerleave", () => hlF?.clear());
      refreshNote();
      document.querySelectorAll(".xai-chip.xai-on").forEach((c) => c.classList.remove("xai-on"));
      anchor.classList.add("xai-on");
    }

    function refreshNote() {
      if (!note) return;
      const r = results.get(noteId);
      note.setAttribute("aria-label", r?.score != null ? `${T.score} ${r.score}` : T.score);
      note.innerHTML = `<span class="lk" aria-hidden="true"></span>${noteBody(noteId)}`;
      positionNote();
    }

    function positionNote() {
      if (!note || !noteAnchor?.isConnected) return closeNote();
      const el = byId.get(noteId);
      const col = (el?.closest('article[data-testid="tweet"]') ?? el)?.getBoundingClientRect();
      const a = noteAnchor.getBoundingClientRect();
      const W = 238, gap = 16;
      const lk = note.querySelector(".lk");
      let left, top;
      if (col && col.right + gap + W + 12 < innerWidth - 62) {
        left = col.right + gap;
        top = Math.max(col.top, 12);
        lk.style.cssText = `left:-${gap}px;top:21px;width:${gap}px`;
      } else {
        left = Math.min(Math.max(12, a.left), innerWidth - W - 66);
        top = a.bottom + 8;
        lk.style.cssText = "display:none";
      }
      note.style.position = "absolute";
      note.style.left = left + scrollX + "px";
      note.style.top = top + scrollY + "px";
    }

    function closeNote() {
      note?.remove();
      document.querySelectorAll(".xai-chip.xai-on").forEach((c) => c.classList.remove("xai-on"));
      note = noteId = noteAnchor = null;
      hlF?.clear();
    }

    function onRunError(e) {
      if (vs.status !== "verifying") vs = { status: "err", error: e, n: 0 };
    }

    const onSettings = () => {
      if (panel.classList.contains("show")) drawPanel();
    };

    // ---------- 配料表 ----------
    const ING_COLORS = ["#f5891f", "#f2be1a", "#86bf3c"];
    const isAiIng = (n) => /AI/i.test(n);
    const isSelfIng = (n) => /本人|亲笔|actually|themsel|human/i.test(n);
    function ingColors(list) {
      let k = 0;
      return list.map((x) => (isAiIng(x.name) ? "#e0245e" : isSelfIng(x.name) ? "#14a395" : ING_COLORS[Math.min(2, k++)]));
    }
    function labelHtml(r, n) {
      const cols = ingColors(r.ingredients);
      const bar = r.ingredients.map((x, i) => `<i style="flex:${x.pct};background:${cols[i]}"></i>`).join("");
      const leg = r.ingredients.map((x, i) => `<div><i style="background:${cols[i]}"></i><span>${esc(x.name)}</span><b>${x.pct}<small>%</small></b></div>`).join("");
      return `<div class="lh"><b>${esc(T.pLabel)}</b><span>${esc(T.pLabelNote(n))}</span></div><div class="stack">${bar}</div><div class="leg">${leg}</div>`;
    }

    // ---------- 分享图：1200×675，正好是 X 帖子里图片的比例（手机信息流里只有约 330pt 宽，关键信息要大） ----------
    const SHARE_BG = [["#2cc4b3", "#0b7268"], ["#9fd65a", "#4e7a16"], ["#f0b400", "#8a6a00"], ["#ffa24d", "#a8520a"], ["#ff5c8a", "#a3123f"]];
    // 中文字体：Mac 苹方 → 冬青黑 → 思源/Noto（Linux）→ Windows 微软雅黑；英文和数字仍用 Outfit
    const FUI = '"XAI Outfit", "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", -apple-system, system-ui, sans-serif';
    const FNUM = '"XAI Barlow", "Barlow Condensed", "DIN Condensed", system-ui, sans-serif';
    async function bitmapOf(url) {
      if (!url) return null;
      try {
        const res = await fetch(url);
        if (!res.ok) return null;
        return await createImageBitmap(await res.blob());
      } catch {
        return null;
      }
    }
    // 中文按字断行，英文按词断行
    const zhSeg = typeof Intl !== "undefined" && Intl.Segmenter ? new Intl.Segmenter("zh", { granularity: "word" }) : null;
    function wrapLines(ctx, text, width, max) {
      // 中文按词断行（「一点」「每一分钱」不被拆开），词太长或浏览器不支持时退回按字
      const tokens = [];
      for (const t of text.match(/[⺀-鿿豈-﫿＀-￯　-〿]+|[^\s⺀-鿿豈-﫿＀-￯　-〿]+|\s+/g) ?? []) {
        if (!/[⺀-鿿豈-﫿＀-￯　-〿]/.test(t)) tokens.push(t);
        else if (zhSeg) for (const { segment } of zhSeg.segment(t)) segment.length > 4 ? tokens.push(...segment) : tokens.push(segment);
        else tokens.push(...t);
      }
      const lines = [];
      let cur = "";
      for (const t of tokens) {
        const next = cur + t;
        // 句号、逗号、右引号这类标点不放在行首，宁可这一行稍微超一点
        if (/^[。，、！？；：」』）)”’》.,!?;:]$/.test(t)) {
          cur = next;
          continue;
        }
        if (ctx.measureText(next.trimEnd()).width > width && cur.trim()) {
          let carry = "";
          while (/[「『（(“‘《]$/.test(cur)) (carry = cur.slice(-1) + carry), (cur = cur.slice(0, -1));
          lines.push(cur.trim());
          cur = carry + (/^\s+$/.test(t) ? "" : t);
        } else cur = next;
      }
      if (cur.trim()) lines.push(cur.trim());
      if (lines.length > max) {
        lines.length = max;
        let l = lines[max - 1];
        while (l && ctx.measureText(l + "…").width > width) l = l.slice(0, -1);
        lines[max - 1] = l + "…";
      }
      return lines;
    }
    function rr(ctx, x, y, w, h, r) {
      ctx.beginPath();
      ctx.roundRect(x, y, w, h, r);
    }
    // ---------- v2：手机信息流里也看得清（头像、名字、结论放大） ----------
    // 1200×675 在手机上大约只显示 330px 宽（缩到 0.27 倍），所以关键字号都按「缩小后 ≥ 11px」来定
    function fitFont(ctx, text, weight, size, min, width, fam = FUI) {
      ctx.font = `${weight} ${size}px ${fam}`;
      while (ctx.measureText(text).width > width && size > min) ctx.font = `${weight} ${(size -= 2)}px ${fam}`;
      return size;
    }
    // 大头像：白色描边 + 浅色投影，没有头像时画一个半透明圆
    function bigAvatar(ctx, avatar, cx, cy, r) {
      ctx.save();
      ctx.shadowColor = "rgba(0,0,0,.22)";
      ctx.shadowBlur = 24;
      ctx.shadowOffsetY = 6;
      ctx.beginPath();
      ctx.arc(cx, cy, r + 6, 0, Math.PI * 2);
      ctx.fillStyle = "#fff";
      ctx.fill();
      ctx.restore();
      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(255,255,255,.35)";
      ctx.fill();
      if (avatar) {
        ctx.clip();
        ctx.drawImage(avatar, cx - r, cy - r, r * 2, r * 2);
      }
      ctx.restore();
    }
    // 名字 + @handle，名字太长就缩小，最小 34px
    function bigName(ctx, name, handle, x, y, width) {
      ctx.fillStyle = "#fff";
      ctx.textBaseline = "alphabetic";
      const nm = name || handle;
      const ns = fitFont(ctx, nm, 600, 58, 34, width);
      ctx.fillText(wrapLines(ctx, nm, width, 1)[0] ?? handle, x, y);
      ctx.font = `500 28px ${FUI}`;
      ctx.globalAlpha = 0.85;
      ctx.fillText(wrapLines(ctx, "@" + handle, width, 1)[0], x, y + 44);
      ctx.globalAlpha = 1;
      return ns;
    }
    function footer(ctx, logoBmp, x, y, tail, right, rx) {
      if (logoBmp) ctx.drawImage(logoBmp, x, y - 26, 34, 34);
      ctx.fillStyle = "#0f1012";
      ctx.font = `600 20px ${FUI}`;
      ctx.fillText(T.app, x + 44, y);
      const bw = ctx.measureText(T.app).width;
      ctx.fillStyle = "#536471";
      ctx.font = `400 20px ${FUI}`;
      ctx.fillText(" · " + tail, x + 44 + bw, y);
      if (right) {
        ctx.textAlign = "right";
        ctx.font = `400 16px ${FUI}`;
        ctx.fillText(right, rx, y);
        ctx.textAlign = "left";
      }
    }

    async function drawShare(handle, p) {
      const r = p.result;
      const lv = lvOf(r.score);
      await Promise.all([`600 20px ${FUI}`, `400 20px ${FUI}`, `500 20px ${FUI}`, `600 20px ${FNUM}`].map((f) => document.fonts.load(f).catch(() => {})));
      const [avatar, logoBmp] = await Promise.all([bitmapOf(p.avatar), bitmapOf(chrome.runtime.getURL("icons/icon-128.png"))]);
      const c = document.createElement("canvas");
      c.width = 2400;
      c.height = 1350;
      const ctx = c.getContext("2d");
      ctx.scale(2, 2);
      const LW = 520;
      const g = ctx.createLinearGradient(0, 0, 360, 675);
      g.addColorStop(0, SHARE_BG[lv][0]);
      g.addColorStop(1, SHARE_BG[lv][1]);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, LW, 675);
      ctx.fillStyle = "#fff";
      ctx.fillRect(LW, 0, 1200 - LW, 675);
      // 左：大头像 + 名字 + 称号 + 分数
      bigAvatar(ctx, avatar, 144, 150, 96);
      bigName(ctx, p.name, handle, 48, 318, LW - 90);
      ctx.fillStyle = "#fff";
      const title = T.titles[lv][0];
      const ts = fitFont(ctx, title, 600, LANG === "zh" ? 92 : 78, 48, LW - 90);
      ctx.fillText(title, 46, 470);
      ctx.font = `600 168px ${FNUM}`;
      ctx.fillText(String(r.score), 44, 636);
      const nw = ctx.measureText(String(r.score)).width;
      ctx.font = `500 24px ${FUI}`;
      ctx.globalAlpha = 0.9;
      const al = wrapLines(ctx, T.pAvg, 150, 2);
      al.forEach((l, i) => ctx.fillText(l, 44 + nw + 16, 630 - (al.length - 1 - i) * 30));
      ctx.globalAlpha = 1;
      // 右：标签、点评、配料表（点开大图再看的细节）
      const X = 572, W = 1200 - X - 48;
      const roast = r.roast || T.titles[lv][2];
      ctx.font = `400 28px ${FUI}`;
      const lines = wrapLines(ctx, roast, W - 46, 3);
      const tagsOk = r.tags.filter((t) => T.tags[t]).slice(0, 3);
      const ing = r.ingredients.slice(0, 4);
      const boxH = 120 + Math.ceil(ing.length / 2) * 50 + 8;
      let y = Math.max(festive() ? 70 : 48, Math.round((590 - ((tagsOk.length ? 80 : 0) + lines.length * 40 + 30 + boxH)) / 2));
      const mix = (hex, to, k) => "#" + [1, 3, 5].map((i) => Math.round(parseInt(hex.slice(i, i + 2), 16) * k + to * (1 - k)).toString(16).padStart(2, "0")).join("");
      let x = X;
      for (const t of tagsOk) {
        const [emo, col] = TAG_META[t];
        ctx.font = `500 24px ${FUI}`;
        const w = ctx.measureText(T.tags[t]).width + 78;
        if (x + w > X + W) break;
        ctx.fillStyle = mix(col, 255, 0.11);
        rr(ctx, x, y, w, 56, 28);
        ctx.fill();
        ctx.fillStyle = "#fff";
        ctx.beginPath();
        ctx.arc(x + 28, y + 28, 21, 0, Math.PI * 2);
        ctx.fill();
        ctx.font = `23px "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif`;
        ctx.textAlign = "center";
        ctx.fillStyle = "#0f1012";
        ctx.fillText(emo, x + 28, y + 36);
        ctx.textAlign = "left";
        ctx.font = `500 24px ${FUI}`;
        ctx.fillStyle = mix(col, 15, 0.62);
        ctx.fillText(T.tags[t], x + 58, y + 37);
        x += w + 10;
      }
      if (tagsOk.length) y += 80;
      ctx.fillStyle = "#3b8bf6";
      ctx.font = `700 66px Georgia, serif`;
      ctx.fillText("“", X - 2, y + 48);
      ctx.fillStyle = "#0f1012";
      ctx.font = `400 28px ${FUI}`;
      lines.forEach((l, i) => ctx.fillText(l, X + 44, y + 30 + i * 40));
      y += lines.length * 40 + 30;
      ctx.fillStyle = "#f6f7f9";
      rr(ctx, X, y, W, boxH, 24);
      ctx.fill();
      ctx.fillStyle = "#0f1012";
      ctx.font = `600 26px ${FUI}`;
      ctx.fillText(T.pLabel, X + 26, y + 46);
      ctx.fillStyle = "#536471";
      ctx.font = `400 17px ${FUI}`;
      ctx.textAlign = "right";
      ctx.fillText(T.pLabelNote(p.n), X + W - 26, y + 45);
      ctx.textAlign = "left";
      const cols = ingColors(r.ingredients).slice(0, 4);
      const bw = W - 52 - 4 * (ing.length - 1);
      const tot = ing.reduce((s, it) => s + it.pct, 0) || 1;
      let bx = X + 26;
      ing.forEach((it, i) => {
        const w = Math.max(12, (bw * it.pct) / tot);
        const first = i === 0, last = i === ing.length - 1;
        ctx.fillStyle = cols[i];
        ctx.beginPath();
        ctx.roundRect(bx, y + 66, Math.min(w, X + W - 26 - bx), 30, [first ? 15 : 7, last ? 15 : 7, last ? 15 : 7, first ? 15 : 7]);
        ctx.fill();
        bx += w + 4;
      });
      const colW = (W - 52 - 36) / 2;
      ing.forEach((it, i) => {
        const lx = X + 26 + (i % 2) * (colW + 36), ly = y + 122 + Math.floor(i / 2) * 50;
        ctx.fillStyle = cols[i];
        rr(ctx, lx, ly + 3, 16, 16, 5);
        ctx.fill();
        ctx.fillStyle = "#0f1012";
        ctx.font = `400 22px ${FUI}`;
        ctx.font = `600 34px ${FNUM}`;
        const numW = ctx.measureText(String(it.pct)).width + 24;
        ctx.font = `400 22px ${FUI}`;
        ctx.fillText(wrapLines(ctx, it.name, colW - 26 - numW - 10, 1)[0], lx + 26, ly + 19);
        ctx.textAlign = "right";
        ctx.fillStyle = "#536471";
        ctx.font = `500 20px ${FNUM}`;
        ctx.fillText("%", lx + colW, ly + 21);
        const pw = ctx.measureText("%").width;
        ctx.fillStyle = "#0f1012";
        ctx.font = `600 34px ${FNUM}`;
        ctx.fillText(String(it.pct), lx + colW - pw - 2, ly + 21);
        ctx.textAlign = "left";
      });
      ctx.fillStyle = "#8b98a5";
      ctx.font = `400 16px ${FUI}`;
      ctx.textAlign = "right";
      ctx.fillText(r.source === "llm" ? T.pBy(prettyModel(r.model)) : T.pByLocal, X + W - 4, y + boxH + 30);
      ctx.textAlign = "left";
      footer(ctx, logoBmp, X, 640, T.pShareTail);
      if (festive()) festShare(ctx, LW);
      return c;
    }
    // ---------- 圣诞装饰（画在分享图上） ----------
    const xDraw = (ctx, x, y, k, rot, fn) => {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.scale(k, k);
      fn();
      ctx.restore();
    };
    const xFill = (ctx, col, d) => ((ctx.fillStyle = col), ctx.fill(new Path2D(d)));
    const xDot = (ctx, col, x, y, r) => {
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    };
    const xHat = (ctx, x, y, w) =>
      xDraw(ctx, x, y, w / 48, -0.28, () => {
        xFill(ctx, "#e0304a", "M7 30C8 14 20 5 32 7c7 1.2 11 6 13 13l-6 3c-2-5-5-7-9-6 4 4 6 9 6 14z");
        xFill(ctx, "#c2203a", "M7 30C8 14 20 5 32 7c-9 2-16 10-17 23z");
        ctx.fillStyle = "#fff";
        rr(ctx, 3, 28, 36, 9, 4.5);
        ctx.fill();
        xDot(ctx, "#fff", 43, 22, 5);
      });
    const xTree = (ctx, x, y, w) =>
      xDraw(ctx, x, y, w / 60, 0, () => {
        ctx.fillStyle = "#8a5a2b";
        rr(ctx, 26, 66, 8, 12, 2);
        ctx.fill();
        xFill(ctx, "#1f7a5c", "M30 4l14 20h-7l12 18h-8l13 22H6l13-22h-8l12-18h-7z");
        xFill(ctx, "#2a9470", "M30 4l14 20h-7l12 18h-8l13 22H30z");
        [["#e8b04a", 24, 30], ["#e0304a", 37, 40], ["#3b8bf6", 22, 52], ["#e8b04a", 40, 57]].forEach(([c, a, b]) => xDot(ctx, c, a, b, 3));
        xDot(ctx, "#e0304a", 31, 20, 2.5);
        xFill(ctx, "#f2be1a", "M30 0l1.8 3.8 4.2.5-3.1 2.9.8 4.1L30 9.300l-3.700 2 .8-4.100L24 4.300l4.200-.5z");
      });
    const xGift = (ctx, x, y, w, col) =>
      xDraw(ctx, x, y, w / 40, 0, () => {
        ctx.fillStyle = col;
        rr(ctx, 5, 16, 30, 21, 3);
        ctx.fill();
        rr(ctx, 3, 11, 34, 8, 2.5);
        ctx.fill();
        ctx.fillStyle = "rgba(0,0,0,.12)";
        rr(ctx, 3, 11, 34, 8, 2.5);
        ctx.fill();
        ctx.fillStyle = "#f2be1a";
        ctx.fillRect(17.5, 11, 5, 26);
        xFill(ctx, "#f2be1a", "M20 11c-3-7-10-7-10-3s6 4 10 3zm0 0c3-7 10-7 10-3s-6 4-10 3z");
      });
    const xFlake = (ctx, x, y, w, alpha) =>
      xDraw(ctx, x, y, w / 24, 0, () => {
        ctx.strokeStyle = `rgba(255,255,255,${alpha})`;
        ctx.lineWidth = 1.6;
        ctx.lineCap = "round";
        ctx.stroke(new Path2D("M12 2v20M3.3 7l17.4 10M3.3 17l17.4-10M12 5.5l-2.5-2M12 5.5l2.5-2M12 18.5l-2.5 2M12 18.5l2.5 2M6.4 8.8l-3-.6M6.4 8.8l-1-2.900M17.6 15.2l3 .6M17.6 15.2l1 2.900M6.4 15.2l-3 .6M6.4 15.2l-1 2.900M17.6 8.8l3-.6M17.6 8.8l1-2.900"));
      });
    function xLights(ctx, x0, w, y0 = 8) {
      const cols = ["#e0304a", "#e8b04a", "#1f7a5c", "#3b8bf6"], n = Math.floor(w / 56), sag = 30;
      ctx.strokeStyle = "#3a4250";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(x0, y0 + 4);
      ctx.quadraticCurveTo(x0 + w / 2, y0 + 4 + sag, x0 + w, y0 + 4);
      ctx.stroke();
      for (let i = 1; i < n; i++) {
        const t = i / n, x = x0 + w * t, y = y0 + 4 + 2 * sag * t * (1 - t);
        ctx.fillStyle = "#3a4250";
        ctx.fillRect(x - 2, y, 4, 4);
        ctx.fillStyle = cols[i % 4];
        ctx.beginPath();
        ctx.ellipse(x, y + 9, 4.5, 6, 0, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    // 左边色块底部的雪地
    function xHill(ctx, w, h = 675, hh = 36) {
      ctx.save();
      ctx.translate(0, h - hh);
      ctx.scale(w / 470, hh / 70);
      xFill(ctx, "rgba(255,255,255,.28)", "M0 40C80 10 150 14 235 34s160 14 235-14V70H0z");
      xFill(ctx, "#fff", "M0 56C90 30 170 40 250 52s150 6 220-10V70H0z");
      ctx.restore();
    }
    function xStamp(ctx, x, y) {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(0.14);
      ctx.font = `600 ${LANG === "zh" ? 15 : 11.5}px ${FUI}`;
      const w = ctx.measureText(T.gStamp).width + 26;
      ctx.strokeStyle = "rgba(255,255,255,.9)";
      ctx.lineWidth = 2.5;
      rr(ctx, -w, 0, w, 46, 11);
      ctx.stroke();
      ctx.fillStyle = "#fff";
      ctx.textAlign = "center";
      ctx.fillText(T.gStamp, -w / 2, 21);
      ctx.font = `400 11px ${FUI}`;
      ctx.globalAlpha = 0.9;
      ctx.fillText(String(new Date().getFullYear()), -w / 2, 37);
      ctx.restore();
    }
    // 成分报告分享图上的圣诞装饰
    function festShare(ctx, LW) {
      [[300, 70, 22, 0.6], [440, 210, 26, 0.6], [470, 380, 18, 0.5], [270, 200, 14, 0.55], [400, 120, 14, 0.5], [330, 400, 12, 0.5]].forEach(([x, y, w, a]) => xFlake(ctx, x, y, w, a));
      xTree(ctx, 418, 540, 84);
      xHill(ctx, LW, 675, 30);
      xHat(ctx, 50, 40, 120);
      xStamp(ctx, LW - 24, 34);
      xLights(ctx, LW, 1200 - LW);
    }

    // 段落最后一行只剩一两个字（比如「会。」）很难看：从上一行挪一个词下来，最多挪 3 次
    function wrapBalanced(ctx, para, width, max) {
      const ls = wrapLines(ctx, para, width, max);
      const short = () => ls.length > 1 && ctx.measureText(ls[ls.length - 1]).width < width * 0.24;
      for (let k = 0; k < 3 && short(); k++) {
        const prev = ls[ls.length - 2];
        const toks = zhSeg && /[⺀-鿿]/.test(prev) ? [...zhSeg.segment(prev)].map((x) => x.segment) : prev.split(/(?<=\s)/);
        if (toks.length < 3) break;
        // 挪完上一行要还剩九成宽，否则改成只挪一个字（中文）或放弃
        const take = (arr) => {
          let mv = arr.pop();
          // 标点不放在行首：连同前面的词一起挪
          while (/^[。，、！？；：」』）)”’》.,!?;:\s]+$/.test(mv) && arr.length > 2) mv = arr.pop() + mv;
          return [arr.join("").trimEnd(), mv];
        };
        let [rest, mv] = take([...toks]);
        if (ctx.measureText(rest).width < width * 0.9 && /[⺀-鿿]/.test(prev)) [rest, mv] = take(Array.from(prev));
        if (ctx.measureText(rest).width < width * 0.86) break;
        ls[ls.length - 2] = rest;
        ls[ls.length - 1] = mv.trimStart() + (/[⺀-鿿]/.test(mv) ? "" : " ") + ls[ls.length - 1];
      }
      return ls;
    }
    function wrapPara(ctx, text, width, max) {
      const out = [];
      for (const para of text.split("\n")) {
        if (!para.trim()) out.push("");
        else out.push(...wrapBalanced(ctx, para, width, max));
        if (out.length >= max) break;
      }
      return out.slice(0, max);
    }
    // 圣诞祝福分享图
    async function drawGreeting(handle, p, text, me, why = []) {
      await Promise.all([`600 20px ${FUI}`, `400 20px ${FUI}`, `500 20px ${FUI}`].map((f) => document.fonts.load(f).catch(() => {})));
      const [avatar, logoBmp] = await Promise.all([bitmapOf(p.avatar), bitmapOf(chrome.runtime.getURL("icons/icon-128.png"))]);
      const c = document.createElement("canvas");
      c.width = 2400;
      c.height = 1350;
      const ctx = c.getContext("2d");
      ctx.scale(2, 2);
      const LW = 480;
      const g = ctx.createLinearGradient(0, 0, 300, 675);
      g.addColorStop(0, "#2a9470");
      g.addColorStop(0.55, "#1f7a5c");
      g.addColorStop(1, "#14533f");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, LW, 675);
      ctx.fillStyle = "#fff";
      ctx.fillRect(LW, 0, 1200 - LW, 675);
      [[400, 80, 26, 0.7], [300, 60, 16, 0.55], [430, 230, 18, 0.6], [330, 180, 12, 0.5], [440, 400, 22, 0.55], [380, 330, 14, 0.5]].forEach(([x, y, w, a]) => xFlake(ctx, x, y, w, a));
      // 左：大头像（戴圣诞帽）+ 名字 + 一句话说明这是什么
      bigAvatar(ctx, avatar, 144, 154, 100);
      xHat(ctx, 44, 40, 124);
      bigName(ctx, p.name, handle, 48, 326, LW - 80);
      const tl = (me ? T.gShareTMe : T.gShareT).split("\n");
      const ts = LANG === "zh" ? 50 : 42;
      ctx.fillStyle = "#fff";
      ctx.font = `600 ${ts}px ${FUI}`;
      tl.forEach((l, i) => ctx.fillText(l, 46, 470 + i * ts * 1.16));
      xTree(ctx, 372, 548, 78);
      xHill(ctx, LW, 675, 30);
      // 右：祝福正文，字号按长度自动选，尽量大
      const X = LW + 92, W = 1200 - X - 56;
      const whyH = why.length ? 34 + why.length * 22 : 0;
      const top = 78, bottom = 548 - whyH - (why.length ? 18 : 0);
      // 中文正文：字号上限小一点、行距大一点、字距略松，读起来不挤
      const cjk = /[\u4e00-\u9fff]/.test(text);
      const LH = cjk ? 1.62 : 1.42;
      const ls = (f) => (ctx.letterSpacing = cjk ? `${(f * 0.04).toFixed(1)}px` : "0px");
      let fs = cjk ? 36 : 40, lines;
      do {
        ctx.font = `400 ${fs}px ${FUI}`;
        ls(fs);
        lines = wrapPara(ctx, text, cjk ? W - fs * 0.6 : W, 40);
      } while (lines.length * fs * LH > bottom - top && (fs -= 2) >= 22);
      ctx.letterSpacing = "0px";
      const lh = fs * LH;
      const y0 = Math.max(top, Math.round(top + (bottom - top - lines.length * lh) / 2));
      ctx.fillStyle = "#1f7a5c";
      ctx.font = `700 86px Georgia, serif`;
      ctx.fillText("“", LW + 40, y0 + 56);
      ctx.fillStyle = "#0f1012";
      ctx.font = `400 ${fs}px ${FUI}`;
      ls(fs);
      // 中文两端对齐：除了段落最后一行，每行都撑到同一宽度，右边不再参差
      const base = cjk ? fs * 0.04 : 0;
      const last = (i) => i === lines.length - 1 || !lines[i + 1];
      const full = cjk ? Math.max(0, ...lines.map((l, i) => (last(i) ? 0 : ctx.measureText(l).width))) : 0;
      lines.forEach((l, i) => {
        const n = Array.from(l).length;
        const extra = cjk && !last(i) && n > 1 ? (full - ctx.measureText(l).width) / (n - 1) : 0;
        if (extra > 0 && extra < fs * 0.2) ctx.letterSpacing = `${(base + extra).toFixed(2)}px`;
        ctx.fillText(l, X, y0 + fs + i * lh);
        ls(fs);
      });
      ctx.letterSpacing = "0px";
      if (why.length) {
        const by = 548 - whyH;
        ctx.fillStyle = "#e6eaee";
        ctx.fillRect(LW + 40, by, 1200 - LW - 96, 1);
        ctx.fillStyle = "#8b98a5";
        ctx.font = `500 14px ${FUI}`;
        ctx.fillText(me ? T.gWhyMe : T.gWhy, LW + 40, by + 24);
        ctx.font = `400 15px ${FUI}`;
        why.forEach((w, i) => ctx.fillText("· " + (wrapLines(ctx, w, 1200 - LW - 120, 1)[0] ?? ""), LW + 40, by + 46 + i * 22));
      }
      const note = "🤖 " + (me ? T.gShareAiMe : T.gShareAi(handle));
      fitFont(ctx, note, 500, 21, 15, 1200 - LW - 40 - 56 - 32);
      const nw = ctx.measureText(note).width + 32;
      ctx.fillStyle = "#fff4d6";
      rr(ctx, LW + 40, 562, nw, 44, 14);
      ctx.fill();
      ctx.fillStyle = "#8a5a00";
      ctx.fillText(note, LW + 56, 591);
      footer(ctx, logoBmp, LW + 40, 652, T.gTry);
      xGift(ctx, 1042, 612, 46, "#e0304a");
      xGift(ctx, 1086, 620, 38, "#1f7a5c");
      xGift(ctx, 1122, 624, 34, "#3b8bf6");
      xLights(ctx, LW, 1200 - LW);
      return c;
    }

    async function saveCanvas(c, name, { copy = true, quiet = false } = {}) {
      const blob = await new Promise((res) => c.toBlob(res, "image/png"));
      if (!blob) return;
      let copied = false;
      if (copy) try {
        await navigator.clipboard.write([new ClipboardItem({ "image/png": blob })]);
        copied = true;
      } catch {}
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = name;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 10000);
      if (!quiet) toast(copied ? T.pSavedCopied : T.pSaved);
    }
    async function shareImage(handle) {
      const p = personas.get(handle);
      if (p?.status !== "done") return;
      return saveCanvas(await drawShare(handle, p), `ai-score-${handle}.png`);
    }

    return { update, toast, openNote, closeNote, refreshNote, togglePanel, onSettings, onRunError, noteId: () => noteId, placeDock, ensureHost, openPersona, personaOpen, refreshPersona };
  })();

  // ================= 设置读写 =================
  chrome.storage.local.get(null).then((s) => {
    S = { ...DEFAULTS, ...s };
    // 兼容 v0.2：已经填过 Anthropic Key 的直接视为配置完成
    if (s.backend === "claude" || s.apiKey) {
      S.backend = s.backend === "local" ? "local" : "llm";
      if (s.apiKey && !S.keys.anthropic) S.keys = { ...S.keys, anthropic: s.apiKey };
      if (s.model && !S.models.anthropic) S.models = { ...S.models, anthropic: s.model };
      S.setupDone = true;
      save({ backend: S.backend, keys: S.keys, models: S.models, setupDone: true });
    } else if (s.backend === "local" && s.setupDone === undefined) {
      S.setupDone = true;
    }
    ui.update();
    ui.placeDock();
    if (S.autoStart && S.setupDone) start();
  });

  chrome.storage.onChanged.addListener((changes, area) => {
    if (area !== "local") return;
    for (const [k, v] of Object.entries(changes)) S[k] = v.newValue;
    const engine = ["backend", "provider", "models", "customModel", "baseUrl", "foldHigh"].some((k) => k in changes) || ("keys" in changes && S.verified[S.provider]);
    if (engine && active) restart();
    else if ("showHighlights" in changes) for (const id of results.keys()) paintHighlights(id);
    ui.onSettings();
    ui.update();
  });

  chrome.runtime.onMessage.addListener((msg, _s, reply) => {
    if (msg?.type === "toggleRun") {
      if (!S.setupDone) ui.togglePanel(true, "cfg");
      else active ? stop() : start();
      reply({ active });
    } else if (msg?.type === "getRun") {
      reply({ active });
    } else if (msg?.type === "openSettings") {
      ui.togglePanel(true, "cfg");
      reply({ ok: true });
    }
  });
})();
