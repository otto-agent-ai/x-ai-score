# Privacy Policy · AI Score for X

Last updated: December 6, 2026

AI Score for X ("the extension") is an open-source browser extension that estimates how likely posts on X (Twitter) are to be AI-generated. It has no server, no account system, no analytics and no ads. The developer does not receive any of your data.

## What the extension handles

| Data | Where it comes from | What it is used for | Where it goes |
| --- | --- | --- | --- |
| Text of posts, replies and quotes on x.com pages you are viewing, and the display name / @handle of their authors | The x.com page open in your browser | Scoring how AI-like the text is, building an "ingredient report" for a profile you choose to test, and writing a greeting card in that account's style when you ask for one | Sent only to the AI provider you selected (see below). Nothing is sent when you use Local rules. |
| Your API key for the provider you chose | You type it into the settings panel | Authenticating requests to that provider | Stored in `chrome.storage.local` on your device. Sent only to that provider's API, in the request header. |
| Settings (provider, model, custom Base URL, switches) and scores for posts already checked | Your choices and the results of checks | Making the extension work | Stored on your device only (`chrome.storage.local` / `chrome.storage.session`). |

The extension does not read direct messages, notifications or settings pages, and does not read your browsing history or any site other than x.com / twitter.com.

## Third-party AI providers

Scoring with a model is optional and only happens after you choose a provider and enter your own API key. Post text is then sent directly from your browser to that provider, for example Anthropic (Claude), OpenAI, Google (Gemini), DeepSeek, Alibaba Cloud (Qwen), Moonshot (Kimi), Zhipu (GLM), OpenRouter, or a custom OpenAI-compatible endpoint you enter. That provider's own privacy policy and terms govern how it processes the request. If you choose "Local rules", all scoring happens on your device and nothing leaves your browser.

## What the extension does not do

- It does not collect, store or transmit any data to the developer.
- It does not sell or transfer user data to third parties, except to the AI provider you chose, for the single purpose described above.
- It does not use or transfer user data for purposes unrelated to its single purpose.
- It does not use or transfer user data to determine creditworthiness or for lending purposes.
- It does not use data for advertising, and it does not track you across websites.

The use of information received from Chrome APIs complies with the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the Limited Use requirements.

## Your control

- Remove your key at any time in the settings panel, or switch to Local rules.
- Uninstalling the extension deletes everything it stored in your browser.

## Changes and contact

Changes to this policy are published in this file, and the history is visible in the repository. Questions: open an issue at https://github.com/otto-agent-ai/x-ai-detector/issues.

---

# 隐私政策 · AI 浓度检测 for X

更新日期：2026 年 12 月 6 日

AI 浓度检测 for X（以下称“本插件”）是一个开源浏览器插件，用来估算 X（Twitter）上的帖子由 AI 生成的可能性。本插件没有服务器、没有账号系统、没有统计分析、没有广告。开发者不会收到你的任何数据。

## 本插件会处理的数据

| 数据 | 来源 | 用途 | 去向 |
| --- | --- | --- | --- |
| 你正在浏览的 x.com 页面上的帖子、评论、引用转发的文字，以及作者的昵称和 @用户名 | 你浏览器里打开的 x.com 页面 | 判断文字的 AI 浓度；为你主动检测的主页生成“成分报告”；在你要求时，按该账号的风格写一张祝福卡片 | 只发送给你自己选择的 AI 服务商（见下文）。使用“本地规则”时不发送任何内容。 |
| 你填写的服务商 API Key | 你在设置面板里输入 | 向该服务商发起请求时做身份验证 | 保存在你设备上的 `chrome.storage.local`，只会放在请求头里发给对应服务商的接口。 |
| 设置项（服务商、模型、自定义 Base URL、开关）和已检测帖子的分数 | 你的选择和检测结果 | 让插件正常工作 | 只保存在你的设备上（`chrome.storage.local` / `chrome.storage.session`）。 |

本插件不读取私信、通知和设置页面，不读取你的浏览历史，也不读取 x.com / twitter.com 以外的任何网站。

## 第三方 AI 服务商

用模型打分是可选的，只有在你选择服务商并填入你自己的 API Key 之后才会发生。此时帖子文字会从你的浏览器直接发给该服务商，例如 Anthropic（Claude）、OpenAI、Google（Gemini）、DeepSeek、阿里云（通义千问）、月之暗面（Kimi）、智谱（GLM）、OpenRouter，或你自己填写的 OpenAI 兼容接口。服务商如何处理这些请求，以其自身的隐私政策和服务条款为准。选择“本地规则”时，所有计算都在你的设备上完成，不会有任何内容离开浏览器。

## 本插件不会做的事

- 不向开发者收集、存储或传输任何数据。
- 不出售用户数据，除了为上述单一用途发送给你选择的 AI 服务商外，不向任何第三方传输用户数据。
- 不把用户数据用于与本插件单一用途无关的目的。
- 不把用户数据用于评估信用或贷款。
- 不用于广告，不跨网站追踪你。

本插件对通过 Chrome API 获得的信息的使用，遵守 [Chrome 应用商店用户数据政策](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)，包括其中的“有限使用”（Limited Use）要求。

## 你可以做的

- 随时在设置面板删除 Key，或切换到本地规则。
- 卸载插件会删除它在浏览器里保存的所有内容。

## 变更与联系

本政策的修改会更新在这个文件里，历史记录可以在仓库中查看。有问题请在 https://github.com/otto-agent-ai/x-ai-detector/issues 提 issue。
