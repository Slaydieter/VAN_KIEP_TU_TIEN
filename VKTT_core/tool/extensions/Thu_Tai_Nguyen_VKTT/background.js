importScripts("targets.js");

const { origin } = globalThis.vkttCollectorTargets;

chrome.action.onClicked.addListener(async (tab) => {
  if (tab.id === undefined) return;

  let title = "";
  if (!tab.url?.startsWith(`${origin}/`)) {
    title = "Mở tab game VKTT rồi bấm lại tiện ích.";
  } else {
    try {
      await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        files: ["targets.js", "vendor/jszip.min.js", "collector.js"],
      });
    } catch (error) {
      console.warn("Không mở được công cụ thu thập VKTT", error);
      title = "Không mở được công cụ. Tải lại tab game rồi thử lại.";
    }
  }

  await chrome.action.setBadgeText({ tabId: tab.id, text: title ? "!" : "" });
  await chrome.action.setTitle({ tabId: tab.id, title: title || "VKTT – Thu bản đồ và JavaScript" });
});
