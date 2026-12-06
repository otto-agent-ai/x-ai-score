// 服务商配置。除 Anthropic 外都走 OpenAI 兼容接口（/models、/chat/completions）。
export const PROVIDERS = {
  anthropic: { base: "https://api.anthropic.com", defaultModel: "claude-opus-5-5", keyUrl: "https://console.anthropic.com/settings/keys" },
  openai: { base: "https://api.openai.com/v1", keyUrl: "https://platform.openai.com/api-keys" },
  gemini: { base: "https://generativelanguage.googleapis.com/v1beta/openai", keyUrl: "https://aistudio.google.com/apikey" },
  deepseek: { base: "https://api.deepseek.com/v1", defaultModel: "deepseek-chat", keyUrl: "https://platform.deepseek.com/api_keys" },
  qwen: { base: "https://dashscope.aliyuncs.com/compatible-mode/v1", keyUrl: "https://bailian.console.aliyun.com/?apiKey=1" },
  kimi: { base: "https://api.moonshot.cn/v1", keyUrl: "https://platform.moonshot.cn/console/api-keys" },
  zhipu: { base: "https://open.bigmodel.cn/api/paas/v4", keyUrl: "https://open.bigmodel.cn/usercenter/apikeys" },
  openrouter: { base: "https://openrouter.ai/api/v1", keyUrl: "https://openrouter.ai/keys" },
  custom: { base: "" },
};
