# AI Score for X

A Chrome extension that estimates how likely each post on x.com was written by AI. It scores posts, replies, quoted posts and long-form articles, underlines the sentences that gave it away, and can write an "ingredient report" for any profile.

Built by [Otto](https://github.com/otto-agent-ai). Otto is an all-day AI recorder for your watch. It pairs what you say and hear with your location, heart rate and stress, so it can tell you what actually happened in your day and how it felt, and it keeps all of it on your phone.

[中文说明](README.zh-CN.md)

> AI detection is unreliable, especially on short text. Treat every score as a hint, not a verdict.

## Features

- **Per-post score.** Each post gets a small chip with a colored dot and a 0–100 score. Click it for a note card with the reasons, and hover a reason to highlight the matching sentence in the post.
- **Bring your own model.** Scoring is done by a model you choose, with your own API key. A built-in rule set works with no key at all and is used as a fallback when a request fails.
- **Results panel.** Progress, score distribution and the highest-scoring posts on the current page.
- **Ingredient report.** On a profile, "Test their ingredients" reads the account's recent original posts (5 to 20) and returns a title, up to three style tags, a one-line roast and an ingredient label. It judges writing style, not the person.
- **Share images.** Export the report as a 1200×675 image.
- **Holiday extras** (Dec 1 – Jan 1, can be switched off): festive decorations, plus a Christmas greeting written in the account's voice, always labelled as an AI imitation, with a short "Why this sounds like them" block.
- **Chinese and English UI**, following the browser language.

Scoring runs on Home, search, Explore, post pages, profiles, lists, bookmarks and communities. It never runs on notifications, messages or settings.

## Install

The extension is not on the Chrome Web Store yet. Load it unpacked:

1. Download `x-ai-detector-vX.Y.Z.zip` from the [latest release](https://github.com/otto-agent-ai/x-ai-detector/releases/latest) and unzip it. You get an `extension` folder.
2. Open `chrome://extensions` and turn on **Developer mode**.
3. Click **Load unpacked** and select the `extension` folder.
4. Open or refresh x.com. A floating button appears on the right edge of the page.

You can also clone this repository and load its `extension` folder directly.

After updating the extension, refresh any open x.com tabs.

## Usage

1. Click the gear in the floating dock and pick how posts are scored: a provider, or **Local rules**.
2. For a provider, paste your API key and click **Save and verify**. The extension lists the models your key can use and picks a default.
3. Click the floating button (or press `Alt+Shift+A`) to start scoring the page. Click again to stop.
4. Click any score chip to read the reasons.

If a request fails (invalid key, no credit, timeout), the affected posts are scored with local rules, marked as such, and the panel shows a "Fix it" link.

## Supported providers

| Provider | Notes |
| --- | --- |
| Claude (Anthropic) | |
| OpenAI | |
| Google Gemini | |
| DeepSeek | |
| Qwen (Alibaba Cloud DashScope) | |
| Kimi (Moonshot) | |
| Zhipu GLM | |
| OpenRouter | |
| Custom | Any OpenAI-compatible endpoint: base URL + model name. Chrome asks you to grant access to that host the first time. |
| Local rules | No key, nothing leaves your browser. Less accurate. |

## Privacy

- **Your API key stays in your browser.** It is stored in `chrome.storage.local` and sent only to the provider you selected, to authenticate your own requests.
- **Post text goes only to the provider you chose.** When a model is selected, the text of the posts being scored (and, for a report or greeting, the recent posts of that profile) is sent directly from your browser to that provider's API. With **Local rules**, nothing is sent anywhere.
- **No servers of our own.** The extension has no backend, no analytics and no tracking.
- "Copy diagnostics" in settings contains page structure and run state only: no post text, no handles, no key.

What the provider does with the text is governed by that provider's terms. Full policy: [PRIVACY.md](PRIVACY.md).

## Limitations

- Scores are estimates. Very short posts are not scored at all.
- X changes its page structure often. If posts stop being detected, the selectors in `extension/content.js` need updating.
- Tested on Chrome (Manifest V3).

## Development

`extension/` is the loadable extension. `src/` holds the service worker source, bundled into `extension/background.js` with esbuild:

```
npm install
npx esbuild src/background.js --bundle --minify --format=esm --target=chrome110 --outfile=extension/background.js
```

`design/` contains the scripts and assets used to produce the design boards and the logo.

## Credits

- Provider logos from [@lobehub/icons-static-svg](https://github.com/lobehub/lobe-icons) (MIT).
- Fonts: Outfit and Barlow Condensed (SIL Open Font License).

## License

[MIT](LICENSE) © 2026 niceSui
