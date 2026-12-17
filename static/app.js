const appShell = document.getElementById("appShell");
const chatScroll = document.getElementById("chatScroll");
const welcomeScreen = document.getElementById("welcomeScreen");
const messagesEl = document.getElementById("messages");

const fileInput = document.getElementById("fileInput");
const attachBtn = document.getElementById("attachBtn");
const dropzone = document.getElementById("dropzone");
const attachmentBar = document.getElementById("attachmentBar");

const chatInput = document.getElementById("chatInput");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");

const modelStatus = document.getElementById("modelStatus");
const statusText = modelStatus.querySelector(".status-text");

const themeToggleBtn = document.getElementById("themeToggleBtn");
const themeIcon = document.getElementById("themeIcon");
const themeLabel = document.getElementById("themeLabel");

let pendingAttachments = [];
let lastDiagnosedLabel = null;
let isSending = false;

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatMarkdownLight(text) {
  return escapeHtml(text)
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/\*(.+?)\*/g, "<em>$1</em>");
}

function scrollToBottom() {
  chatScroll.scrollTop = chatScroll.scrollHeight;
}

function updateSendState() {
  const hasText = chatInput.value.trim().length > 0;
  sendBtn.disabled = isSending || (!hasText && pendingAttachments.length === 0);
}

function renderAttachments() {
  attachmentBar.innerHTML = "";
  if (pendingAttachments.length === 0) {
    attachmentBar.classList.add("hidden");
    updateSendState();
    return;
  }

  attachmentBar.classList.remove("hidden");
  pendingAttachments.forEach((item, idx) => {
    const chip = document.createElement("div");
    chip.className = "attachment-chip";

    const img = document.createElement("img");
    img.src = item.url;
    img.alt = item.file.name;

    const name = document.createElement("span");
    name.className = "mono";
    name.textContent = item.file.name;

    const removeBtn = document.createElement("button");
    removeBtn.type = "button";
    removeBtn.className = "icon-btn";
    removeBtn.setAttribute("aria-label", `Remove ${item.file.name}`);
    removeBtn.textContent = "×";
    removeBtn.addEventListener("click", () => {
      URL.revokeObjectURL(item.url);
      pendingAttachments.splice(idx, 1);
      renderAttachments();
    });

    chip.appendChild(img);
    chip.appendChild(name);
    chip.appendChild(removeBtn);
    attachmentBar.appendChild(chip);
  });
  updateSendState();
}

function addAttachments(fileList) {
  const files = Array.from(fileList || []).filter((f) => f && f.type.startsWith("image/"));
  if (files.length === 0) return;
  files.forEach((file) => {
    pendingAttachments.push({
      file,
      url: URL.createObjectURL(file),
    });
  });
  fileInput.value = "";
  renderAttachments();
}

function clearAttachments(revokeUrls = true) {
  if (revokeUrls) {
    pendingAttachments.forEach((item) => URL.revokeObjectURL(item.url));
  }
  pendingAttachments = [];
  fileInput.value = "";
  renderAttachments();
}

function appendUserMessage(text, imageUrls = []) {
  appShell.classList.remove("is-home");
  welcomeScreen.classList.add("hidden");
  const wrapper = document.createElement("div");
  wrapper.className = "msg-user";

  if (imageUrls.length > 0) {
    const gallery = document.createElement("div");
    gallery.className = "msg-user-gallery";
    imageUrls.forEach((url) => {
      const img = document.createElement("img");
      img.className = "msg-user-img";
      img.src = url;
      img.alt = "Uploaded coconut leaf";
      gallery.appendChild(img);
    });
    wrapper.appendChild(gallery);
  }

  if (text) {
    const bubble = document.createElement("div");
    bubble.className = "msg-user-bubble";
    bubble.textContent = text;
    wrapper.appendChild(bubble);
  }

  messagesEl.appendChild(wrapper);
  scrollToBottom();
}

function createBotMessageContainer() {
  welcomeScreen.classList.add("hidden");
  const row = document.createElement("div");
  row.className = "msg-bot is-thinking";

  const avatar = document.createElement("div");
  avatar.className = "bot-avatar";
  avatar.textContent = "✦";

  const body = document.createElement("div");
  body.className = "bot-body";
  body.innerHTML = `<div class="typing-dots"><span></span><span></span><span></span></div>`;

  row.appendChild(avatar);
  row.appendChild(body);
  messagesEl.appendChild(row);
  scrollToBottom();
  return { row, body };
}

function appendMessageActions(bodyEl, plainText) {
  const actions = document.createElement("div");
  actions.className = "msg-actions";

  // Copy
  const copyBtn = document.createElement("button");
  copyBtn.type = "button";
  copyBtn.className = "action-icon-btn";
  copyBtn.innerHTML = `<span>Copy</span>`;
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(plainText);
      copyBtn.classList.add("is-active");
      copyBtn.innerHTML = `<span>Copied ✓</span>`;
      setTimeout(() => {
        copyBtn.classList.remove("is-active");
        copyBtn.innerHTML = `<span>Copy</span>`;
      }, 1800);
    } catch {
      copyBtn.innerHTML = `<span>Copy failed</span>`;
    }
  });

  // Like
  const likeBtn = document.createElement("button");
  likeBtn.type = "button";
  likeBtn.className = "action-icon-btn";
  likeBtn.setAttribute("aria-label", "Like response");
  likeBtn.innerHTML = `<span>👍</span><span>Like</span>`;

  // Dislike
  const dislikeBtn = document.createElement("button");
  dislikeBtn.type = "button";
  dislikeBtn.className = "action-icon-btn is-dislike";
  dislikeBtn.setAttribute("aria-label", "Dislike response");
  dislikeBtn.innerHTML = `<span>👎</span><span>Dislike</span>`;

  likeBtn.addEventListener("click", () => {
    const active = likeBtn.classList.toggle("is-active");
    if (active) dislikeBtn.classList.remove("is-active");
  });

  dislikeBtn.addEventListener("click", () => {
    const active = dislikeBtn.classList.toggle("is-active");
    if (active) likeBtn.classList.remove("is-active");
  });

  // Share
  const shareBtn = document.createElement("button");
  shareBtn.type = "button";
  shareBtn.className = "action-icon-btn";
  shareBtn.setAttribute("aria-label", "Share response");
  shareBtn.innerHTML = `<span>↗</span><span>Share</span>`;
  shareBtn.addEventListener("click", async () => {
    try {
      if (navigator.share) {
        await navigator.share({
          title: "Cocos — Coconut Palm Diagnosis",
          text: plainText,
        });
      } else {
        await navigator.clipboard.writeText(plainText);
      }
      shareBtn.classList.add("is-active");
      shareBtn.innerHTML = `<span>Shared ✓</span>`;
      setTimeout(() => {
        shareBtn.classList.remove("is-active");
        shareBtn.innerHTML = `<span>↗</span><span>Share</span>`;
      }, 1800);
    } catch {
      // User cancelled share dialog
    }
  });

  actions.appendChild(copyBtn);
  actions.appendChild(likeBtn);
  actions.appendChild(dislikeBtn);
  actions.appendChild(shareBtn);
  bodyEl.appendChild(actions);
}

async function streamTextInto(bodyEl, fullText) {
  const textEl = document.createElement("div");
  textEl.className = "bot-text";
  bodyEl.innerHTML = "";
  bodyEl.appendChild(textEl);

  const tokens = fullText.split(/(\s+)/);
  let current = "";
  const batchSize = 3;
  for (let i = 0; i < tokens.length; i += batchSize) {
    current += tokens.slice(i, i + batchSize).join("");
    textEl.innerHTML = formatMarkdownLight(current);
    scrollToBottom();
    await new Promise((r) => setTimeout(r, 18));
  }
  appendMessageActions(bodyEl, fullText);
  scrollToBottom();
}

async function streamWordsToElement(el, text, delayMs = 24) {
  const tokens = String(text || "").split(/(\s+)/);
  let current = "";
  const batchSize = 2;
  for (let i = 0; i < tokens.length; i += batchSize) {
    current += tokens.slice(i, i + batchSize).join("");
    el.textContent = current;
    scrollToBottom();
    await new Promise((r) => setTimeout(r, delayMs));
  }
}

async function renderSingleDiagnosisBlock(containerEl, data, photoHeader = "") {
  if (photoHeader) {
    const header = document.createElement("div");
    header.className = "batch-divider";
    header.textContent = photoHeader;
    containerEl.appendChild(header);
  }

  if (data.status === "unable_to_analyze") {
    const card = document.createElement("div");
    card.className = "unable-card stagger-in";
    card.setAttribute("role", "status");
    card.innerHTML = `<p class="unable-title">Unable to analyze</p><p class="unable-desc"></p>`;
    containerEl.appendChild(card);
    await streamWordsToElement(
      card.querySelector(".unable-desc"),
      `This picture (${data.filename || "image"}) does not look like a clear coconut leaf (top confidence: ${data.top_confidence || "—"}). Please upload a close-up photo of a coconut palm leaf so I can diagnose it and suggest medicine.`,
      22
    );
    return `Unable to analyze ${data.filename || "image"}`;
  }

  const top = data.top_predictions || [];
  const advice = data.advice || {};
  const instructions = Array.isArray(advice.instructions) ? advice.instructions : [];

  const predsHtml = top
    .map((item, idx) => {
      const pct = Math.max(0, Math.min(100, item.probability * 100)).toFixed(1);
      return `
        <div>
          <div class="pred-row">
            <span class="pred-label ${idx === 0 ? "is-top" : ""}">${escapeHtml(item.label)}</span>
            <span class="pred-pct">${escapeHtml(item.percentage)}</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill" data-width="${pct}%" style="width: 0%"></div>
          </div>
        </div>
      `;
    })
    .join("");

  const predCard = document.createElement("div");
  predCard.className = "pred-summary stagger-in";
  predCard.innerHTML = `
    <div class="pred-header">
      <span class="pred-tag">Leaf Analysis · Top 3</span>
      <span class="mono">${data.width} × ${data.height}px</span>
    </div>
    ${predsHtml}
  `;
  containerEl.appendChild(predCard);

  const adviceCard = document.createElement("div");
  adviceCard.className = "advice-block stagger-in";
  adviceCard.style.animationDelay = "0.12s";
  adviceCard.innerHTML = `
    <div class="advice-section">
      <h3>About this Condition</h3>
      <p class="js-about"></p>
    </div>

    <div class="advice-section hidden js-med-section">
      <h3>Recommended Medicine</h3>
      <div class="medicine-pill js-med"></div>
    </div>

    <div class="advice-section hidden js-steps-section">
      <h3>How to Apply Medicine (Step-by-Step)</h3>
      <ul class="js-steps"></ul>
    </div>

    <div class="coconut-tip hidden js-tip"></div>
  `;
  containerEl.appendChild(adviceCard);

  requestAnimationFrame(() => {
    predCard.querySelectorAll(".bar-fill").forEach((bar) => {
      bar.style.width = bar.dataset.width || "0%";
    });
  });

  await new Promise((r) => setTimeout(r, 240));

  await streamWordsToElement(adviceCard.querySelector(".js-about"), advice.about || "", 24);

  const medSection = adviceCard.querySelector(".js-med-section");
  medSection.classList.remove("hidden");
  await streamWordsToElement(adviceCard.querySelector(".js-med"), advice.medicine || "", 24);

  if (instructions.length > 0) {
    const stepsSection = adviceCard.querySelector(".js-steps-section");
    const stepsList = adviceCard.querySelector(".js-steps");
    stepsSection.classList.remove("hidden");
    for (const step of instructions) {
      const li = document.createElement("li");
      stepsList.appendChild(li);
      await streamWordsToElement(li, step, 20);
    }
  }

  if (data.coconut_tip) {
    const tipEl = adviceCard.querySelector(".js-tip");
    tipEl.classList.remove("hidden");
    tipEl.innerHTML = `<strong>Coconut Tree Tip:</strong> <span class="js-tip-text"></span>`;
    await streamWordsToElement(tipEl.querySelector(".js-tip-text"), data.coconut_tip, 20);
  }

  return [
    `${photoHeader ? photoHeader + "\n" : ""}Diagnosis: ${top[0]?.label || ""} (${top[0]?.percentage || ""})`,
    `About: ${advice.about || ""}`,
    `Medicine: ${advice.medicine || ""}`,
    `Instructions:\n${instructions.map((s) => `• ${s}`).join("\n")}`,
  ].join("\n\n");
}

async function renderDiagnosisInto(bodyEl, data) {
  bodyEl.innerHTML = "";
  const items = data.status === "batch" && Array.isArray(data.results) ? data.results : [data];
  const summaries = [];

  for (let i = 0; i < items.length; i++) {
    const header = items.length > 1 ? `Photo ${i + 1} · ${items[i].filename || "leaf"}` : "";
    const text = await renderSingleDiagnosisBlock(bodyEl, items[i], header);
    summaries.push(text);
  }

  appendMessageActions(bodyEl, summaries.join("\n\n---\n\n"));
  scrollToBottom();
}

async function handleSend() {
  if (isSending) return;
  const text = chatInput.value.trim();
  const filesToSend = pendingAttachments.map((item) => item.file);
  const previewUrls = pendingAttachments.map((item) => item.url);
  if (!text && filesToSend.length === 0) return;

  isSending = true;
  updateSendState();

  appendUserMessage(text, previewUrls);

  chatInput.value = "";
  chatInput.style.height = "auto";
  clearAttachments(false);

  const { row: botRow, body: botBody } = createBotMessageContainer();

  try {
    if (filesToSend.length > 0) {
      const formData = new FormData();
      filesToSend.forEach((f) => formData.append("files", f));

      const response = await fetch("/api/predict", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Unable to analyze images.");
      }
      if (data.status === "ok" && data.top_predictions?.[0]?.label) {
        lastDiagnosedLabel = data.top_predictions[0].label;
      } else if (data.status === "batch" && Array.isArray(data.results)) {
        const firstOk = data.results.find((r) => r.status === "ok" && r.top_predictions?.[0]?.label);
        if (firstOk) lastDiagnosedLabel = firstOk.top_predictions[0].label;
      }
      botRow.classList.remove("is-thinking");
      await renderDiagnosisInto(botBody, data);
    } else {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: text,
          last_label: lastDiagnosedLabel,
        }),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Unable to get response.");
      }
      botRow.classList.remove("is-thinking");
      await streamTextInto(botBody, data.reply);
    }
  } catch (err) {
    botRow.classList.remove("is-thinking");
    botBody.innerHTML = `
      <div class="unable-card" role="alert">
        <p class="unable-title">Something went wrong</p>
        <p class="unable-desc">${escapeHtml(err.message || "Request failed.")}</p>
      </div>
    `;
    scrollToBottom();
  } finally {
    isSending = false;
    updateSendState();
  }
}

async function fetchHealth() {
  try {
    const response = await fetch("/api/health");
    const data = await response.json();
    if (data.status === "ok") {
      modelStatus.classList.add("ready");
      statusText.textContent = "Model ready";
    } else {
      modelStatus.classList.add("error");
      statusText.textContent = "Model unavailable";
    }
  } catch {
    modelStatus.classList.add("error");
    statusText.textContent = "Server offline";
  }
}

attachBtn.addEventListener("click", () => fileInput.click());

fileInput.addEventListener("change", () => {
  if (fileInput.files?.length) addAttachments(fileInput.files);
});

dropzone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropzone.classList.add("dragover");
});

dropzone.addEventListener("dragleave", () => {
  dropzone.classList.remove("dragover");
});

dropzone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropzone.classList.remove("dragover");
  if (e.dataTransfer?.files?.length) addAttachments(e.dataTransfer.files);
});

chatInput.addEventListener("input", () => {
  chatInput.style.height = "auto";
  chatInput.style.height = `${Math.min(chatInput.scrollHeight, 140)}px`;
  updateSendState();
});

chatInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    if (!sendBtn.disabled) handleSend();
  }
});

sendBtn.addEventListener("click", handleSend);

newChatBtn.addEventListener("click", () => {
  messagesEl.innerHTML = "";
  lastDiagnosedLabel = null;
  clearAttachments();
  welcomeScreen.classList.remove("hidden");
  appShell.classList.add("is-home");
});

document.querySelectorAll(".chip-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const action = btn.dataset.action;
    if (action === "upload") {
      fileInput.click();
      return;
    }
    const prompt = btn.dataset.prompt;
    if (prompt) {
      chatInput.value = prompt;
      updateSendState();
      handleSend();
    }
  });
});

function applyTheme(theme) {
  if (theme === "dark") {
    document.documentElement.setAttribute("data-theme", "dark");
    themeIcon.textContent = "☀";
    themeLabel.textContent = "Light";
  } else {
    document.documentElement.removeAttribute("data-theme");
    themeIcon.textContent = "☾";
    themeLabel.textContent = "Dark";
  }
  localStorage.setItem("cocos_theme", theme);
}

themeToggleBtn.addEventListener("click", () => {
  const isDark = document.documentElement.getAttribute("data-theme") === "dark";
  const nextTheme = isDark ? "light" : "dark";
  if (document.startViewTransition) {
    document.startViewTransition(() => applyTheme(nextTheme));
  } else {
    applyTheme(nextTheme);
  }
});

applyTheme(localStorage.getItem("cocos_theme") || "light");
fetchHealth();
updateSendState();
