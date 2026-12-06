const zh = /^zh/i.test(navigator.language || "");
const L = zh
  ? { title: "AI 浓度检测", hint: "x.com 页面右侧也有悬浮按钮，快捷键 Alt+Shift+A。", run: "检测当前页", stopRun: "停止检测当前页", set: "打开设置", need: "请先打开 x.com 页面（已打开的页面需要刷新一次）" }
  : { title: "AI Score", hint: "There's also a floating button on the right of x.com. Shortcut: Alt+Shift+A.", run: "Scan this page", stopRun: "Stop scanning", set: "Open settings", need: "Open x.com first (refresh pages that were already open)" };
const $ = (id) => document.getElementById(id);
document.documentElement.lang = zh ? "zh-CN" : "en";
$("title").textContent = L.title;
$("hint").textContent = L.hint;
$("run").textContent = L.run;
$("set").textContent = L.set;

async function send(msg) {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  try {
    return await chrome.tabs.sendMessage(tab.id, msg);
  } catch {
    $("msg").textContent = L.need;
    return null;
  }
}

send({ type: "getRun" }).then((r) => {
  if (r) $("run").textContent = r.active ? L.stopRun : L.run;
});
$("run").addEventListener("click", async () => {
  if (await send({ type: "toggleRun" })) window.close();
});
$("set").addEventListener("click", async () => {
  if (await send({ type: "openSettings" })) window.close();
});
