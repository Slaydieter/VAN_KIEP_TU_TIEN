(() => {
  const { origin, baselineCommit, layers, missingTiles, script } = globalThis.vkttCollectorTargets;
  const panelId = "vktt-resource-collector";
  if (location.origin !== origin || document.getElementById(panelId)) return;

  const allTiles = [];
  for (const { z, cot, hang } of layers) {
    for (let col = 0; col < cot; col += 1) {
      for (let row = 0; row < hang; row += 1) {
        allTiles.push(`/map/tiles/z${z}/${col}_${row}.webp`);
      }
    }
  }

  function isWebP(bytes) {
    if (bytes.length < 20) return false;
    const header = String.fromCharCode(...bytes.subarray(0, 12));
    const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    return header.startsWith("RIFF") && header.endsWith("WEBP") && view.getUint32(4, true) + 8 === bytes.length;
  }

  function isJavaScript(bytes, contentType) {
    const mime = contentType.split(";")[0].trim().toLowerCase();
    const prefix = new TextDecoder().decode(bytes.subarray(0, 256)).trimStart();
    return /^(text|application)\/(x-)?(java|ecma)script$/.test(mime) &&
      bytes.length > 0 && !prefix.startsWith("<");
  }

  async function fetchResource(path, stopSignal) {
    const url = new URL(path, origin).href;
    const entry = { path, url };
    const timeout = AbortSignal.timeout(15000);
    try {
      const response = await fetch(url, {
        mode: "same-origin",
        credentials: "same-origin",
        redirect: "error",
        signal: AbortSignal.any([stopSignal, timeout]),
      });
      entry.httpStatus = response.status;
      entry.contentType = response.headers.get("Content-Type") || "";
      if (response.status !== 200) throw new Error(`HTTP ${response.status}`);

      const bytes = new Uint8Array(await response.arrayBuffer());
      if (path === script) {
        if (!isJavaScript(bytes, entry.contentType)) throw new Error("Phản hồi không phải JavaScript");
      } else if (!isWebP(bytes)) {
        throw new Error("Phản hồi không phải WebP hợp lệ");
      }

      const hash = await crypto.subtle.digest("SHA-256", bytes);
      entry.status = "saved";
      entry.bytes = bytes.length;
      entry.sha256 = Array.from(new Uint8Array(hash), (byte) => byte.toString(16).padStart(2, "0")).join("");
      return { entry, bytes };
    } catch (error) {
      entry.status = stopSignal.aborted ? "skipped" : "failed";
      entry.error = stopSignal.aborted ? "Đã dừng" : error.message;
      return { entry };
    }
  }

  async function collect(mode, signal, onProgress) {
    const paths = [...(mode === "all" ? allTiles : missingTiles), script];
    const zip = new JSZip();
    const files = [];
    const startedAt = new Date().toISOString();
    let saved = 0;
    onProgress(0, paths.length, saved);

    for (const path of paths) {
      if (signal.aborted) break;
      const { entry, bytes } = await fetchResource(path, signal);
      files.push(entry);
      if (bytes) {
        zip.file(path.slice(1), bytes);
        saved += 1;
      }
      onProgress(files.length, paths.length, saved);
      if (files.length < paths.length && !signal.aborted) {
        await new Promise((resolve) => setTimeout(resolve, 100));
      }
    }

    for (const path of paths.slice(files.length)) {
      files.push({ path, url: new URL(path, origin).href, status: "skipped", error: "Đã dừng" });
    }
    const total = paths.length;
    const failed = files.filter(({ status }) => status === "failed").length;
    const skipped = total - saved - failed;
    zip.file("bao_cao.json", JSON.stringify({
      origin, baselineCommit, mode, startedAt, finishedAt: new Date().toISOString(),
      total, saved, failed, skipped, files,
    }, null, 2) + "\n");
    const blob = await zip.generateAsync({ type: "blob" });
    return { blob, saved, failed, skipped, total };
  }

  function element(tag, text = "") {
    const node = document.createElement(tag);
    node.textContent = text;
    return node;
  }

  const host = element("div");
  host.id = panelId;
  const shadow = host.attachShadow({ mode: "open" });
  const style = new CSSStyleSheet();
  style.replaceSync(`
    :host { all: initial; position: fixed; z-index: 2147483647; right: 16px; bottom: 16px;
      width: min(370px, calc(100vw - 32px)); color: #211f19; font: 14px/1.45 system-ui, sans-serif; }
    section { background: #fffcf2; border: 1px solid #a78c62; border-radius: 10px;
      padding: 14px; box-shadow: 0 8px 28px #0004; }
    header, footer { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
    header { justify-content: space-between; }
    h2 { margin: 0; font-size: 16px; }
    select, progress { display: block; box-sizing: border-box; width: 100%; margin-top: 10px; }
    label { display: block; margin-top: 12px; }
    label select { margin-top: 4px; }
    p { margin: 10px 0; }
    button, select { font: inherit; color: inherit; background: white; border: 1px solid #a78c62;
      border-radius: 6px; padding: 5px 8px; }
    button:not(:disabled) { cursor: pointer; }
    button:disabled { opacity: .55; }
    button.primary { color: white; background: #235a4a; border-color: #235a4a; }
    button:focus-visible, select:focus-visible { outline: 2px solid #235a4a; outline-offset: 2px; }
  `);
  shadow.adoptedStyleSheets = [style];

  const section = element("section");
  const header = element("header");
  const close = element("button", "Đóng");
  header.append(element("h2", "Thu bản đồ VKTT"), close);
  const label = element("label", "Phạm vi tải");
  const mode = element("select");
  mode.add(new Option(`Phần còn thiếu (${missingTiles.length} ô ảnh)`, "missing"));
  mode.add(new Option(`Cả ba mức zoom (${allTiles.length} ô ảnh)`, "all"));
  label.append(mode);
  const status = element("p", `Mỗi lượt tải kèm ${script.split("/").pop()}.`);
  status.setAttribute("role", "status");
  const progress = element("progress");
  progress.setAttribute("aria-label", "Tiến độ thu tệp");
  progress.value = 0;
  const start = element("button", "Bắt đầu");
  start.className = "primary";
  const stop = element("button", "Dừng");
  const download = element("button", "Tải ZIP");
  stop.disabled = true;
  download.disabled = true;
  const footer = element("footer");
  footer.append(start, stop, download);
  section.append(header, label, progress, status, footer);
  shadow.append(section);
  document.body.append(host);

  let controller;
  let archive;

  close.addEventListener("click", () => host.remove());
  stop.addEventListener("click", () => {
    stop.disabled = true;
    controller?.abort();
  });
  start.addEventListener("click", async () => {
    controller = new AbortController();
    archive = undefined;
    close.disabled = true;
    mode.disabled = true;
    start.disabled = true;
    stop.disabled = false;
    download.disabled = true;
    try {
      const result = await collect(mode.value, controller.signal, (done, total, saved) => {
        progress.max = total;
        progress.value = done;
        status.textContent = `Đã xử lý ${done}/${total} tệp, lưu được ${saved}.`;
      });
      archive = result.blob;
      status.textContent = `Đã lưu ${result.saved}/${result.total} tệp. Lỗi ${result.failed}. Bỏ qua ${result.skipped}.`;
      download.disabled = false;
    } catch (error) {
      status.textContent = `Không tạo được ZIP. ${error.message}`;
    } finally {
      close.disabled = false;
      mode.disabled = false;
      start.disabled = false;
      stop.disabled = true;
    }
  });
  download.addEventListener("click", () => {
    const url = URL.createObjectURL(archive);
    const link = element("a");
    link.href = url;
    link.download = "VKTT_ban_do_va_JS.zip";
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
  });
})();
