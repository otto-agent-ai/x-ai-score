const zh = /^zh/i.test(navigator.language || "");
const origin = new URLSearchParams(location.search).get("o") || "";
const $ = (id) => document.getElementById(id);
$("t").textContent = zh ? "允许访问自定义接口" : "Allow access to your custom endpoint";
$("p").innerHTML = "";
$("p").append(zh ? "插件需要访问 " : "The extension needs access to ", Object.assign(document.createElement("code"), { textContent: origin }), zh ? " 才能调用你填的接口。只会访问这一个地址。" : " to call your endpoint. Only this address is allowed.");
$("go").textContent = zh ? "允许" : "Allow";
$("go").addEventListener("click", async () => {
  const ok = await chrome.permissions.request({ origins: [origin + "/*"] }).catch(() => false);
  $("msg").textContent = ok ? (zh ? "已允许。回到 X 页面，点「重新验证」。" : "Allowed. Go back to X and verify again.") : (zh ? "没有授权。" : "Not allowed.");
});
