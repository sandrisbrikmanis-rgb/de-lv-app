(() => {
  "use strict";

  const LN = window.Capacitor?.Plugins?.LocalNotifications;
  const native = window.Capacitor?.isNativePlatform?.() === true && Boolean(LN);
  const channelId = "reminders";
  const settingsKey = "deLvReminderSettings";
  const studyDateKey = "deLvLastStudyDate";
  const quizKey = "deLvWordQuiz";
  const answeredKey = "deLvWordQuizAnswered";
  const defaults = { daily: false, dailyTime: "18:00", quiz: false, quizCount: 3, promptShown: false };
  const slotTimes = {
    1: ["12:00"],
    3: ["10:00", "14:00", "19:00"],
    5: ["09:00", "11:30", "14:00", "16:30", "19:00"]
  };
  const actionQueue = [];
  let ready = false;
  let wipingProgress = false;
  let settingsModal;
  let quizModal;
  let timer;
  let planning = false;
  let planAgain = false;
  let planPromise;
  let finishPlan;
  let testNow;

  function warn(error) {
    console.warn("[AppReminders]", error);
  }

  function readJson(key, fallback) {
    try {
      return JSON.parse(store.getItem(key)) ?? fallback;
    } catch (error) {
      warn(error);
      return fallback;
    }
  }

  function settings() {
    const saved = { ...defaults, ...readJson(settingsKey, {}) };
    if (!/^(?:[01][0-9]|2[0-3]):[0-5][0-9]$/.test(saved.dailyTime)) saved.dailyTime = defaults.dailyTime;
    if (![1, 3, 5].includes(saved.quizCount)) saved.quizCount = defaults.quizCount;
    return saved;
  }

  function saveSettings(change) {
    store.setItem(settingsKey, JSON.stringify({ ...settings(), ...change }));
    refreshSettingsButton();
    reschedule();
  }

  function now() {
    return testNow ? new Date(testNow) : new Date();
  }

  function dayKey(date) {
    const pad = (part) => String(part).padStart(2, "0");
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
  }

  function offsetDay(date, offset) {
    const day = new Date(date);
    day.setDate(day.getDate() + offset);
    return day;
  }

  function atTime(date, time) {
    const [hour, minute] = time.split(":").map(Number);
    const at = new Date(date);
    at.setHours(hour, minute, 0, 0);
    return at;
  }

  function markStudiedToday() {
    if (!native || wipingProgress) return;
    const today = dayKey(now());
    if (store.getItem(studyDateKey) === today) return;
    store.setItem(studyDateKey, today);
    reschedule();
  }

  function meanings(text) {
    return text.toLowerCase().split(/\s*(?:•|,|;|\/)\s*/).map((part) => part.trim()).filter(Boolean);
  }

  function kind(card) {
    if (card.de_article) return "noun";
    return /^(sich\s+)?[a-zäöüß]+n$/.test(card.de) ? "verb" : "other";
  }

  function shortLabel(text) {
    const first = text.split(" • ")[0];
    const characters = Array.from(first);
    return characters.length > 30 ? characters.slice(0, 29).join("") + "…" : first;
  }

  function shuffle(items) {
    const result = items.slice();
    for (let index = result.length - 1; index > 0; index--) {
      const other = Math.floor(Math.random() * (index + 1));
      [result[index], result[other]] = [result[other], result[index]];
    }
    return result;
  }

  function wordCards() {
    return allEntries().filter((card) =>
      card.type === "word" && groups.includes(card.level) && card.level !== "Sätze" &&
      typeof card.lv === "string" && card.lv.trim() && !isUnwantedCard(card)
    );
  }

  function pickDistractors(card, pool = wordCards()) {
    const correctMeanings = meanings(card.lv);
    const correctLabel = shortLabel(card.lv).toLowerCase();
    const cardKind = kind(card);
    const id = cardId(card);
    const tiers = [[], [], []];
    for (const candidate of pool) {
      if (candidate.de === card.de || cardId(candidate) === id || candidate.lv.length > 60) continue;
      const parts = meanings(candidate.lv);
      const label = shortLabel(candidate.lv).toLowerCase();
      if (!parts.length || label === correctLabel || parts.some((part) => correctMeanings.includes(part))) continue;
      const tier = candidate.level !== card.level ? 2 : Number(kind(candidate) !== cardKind);
      tiers[tier].push({ candidate, parts, label });
    }
    tiers[0].sort((a, b) => Math.abs(a.candidate.lv.length - card.lv.length) - Math.abs(b.candidate.lv.length - card.lv.length));
    const ordered = [...shuffle(tiers[0].slice(0, 20)), ...shuffle(tiers[1]), ...shuffle(tiers[2])];
    for (let index = 0; index < ordered.length; index++) {
      const first = ordered[index];
      const second = ordered.slice(index + 1).find((option) =>
        option.label !== first.label && cardId(option.candidate) !== cardId(first.candidate) &&
        !option.parts.some((part) => first.parts.includes(part))
      );
      if (second) return [first.candidate, second.candidate];
    }
    return [];
  }

  function planDaily(date = now(), prefs = settings(), lastStudy = store.getItem(studyDateKey)) {
    if (!prefs.daily) return [];
    const notifications = [];
    for (let offset = 0; offset < 14; offset++) {
      const day = offsetDay(date, offset);
      const at = atTime(day, prefs.dailyTime);
      if (at.getTime() <= date.getTime() + 60000 || (offset === 0 && lastStudy === dayKey(day))) continue;
      notifications.push({
        id: 1000 + offset,
        title: t("reminders.dailyTitle"),
        body: t("reminders.dailyBody"),
        extra: { kind: "daily" },
        schedule: { at, allowWhileIdle: true }
      });
    }
    return notifications;
  }

  function quizCandidates(day, learned, quiz) {
    const date = dayKey(day);
    const yesterday = dayKey(offsetDay(day, -1));
    const twoDaysAgo = dayKey(offsetDay(day, -2));
    const oldest = dayKey(offsetDay(day, -14));
    const fresh = [];
    const due = [];
    const older = [];
    for (const entry of learned) {
      const review = quiz[entry.id];
      if (review) {
        if (review.done === false && review.next <= date) due.push(entry);
      } else if (entry.learnedDay === yesterday || entry.learnedDay === twoDaysAgo) {
        fresh.push(entry);
      } else if (entry.learnedDay >= oldest && entry.learnedDay < twoDaysAgo) {
        older.push(entry);
      }
    }
    const recentFirst = (a, b) => b.learnedAt - a.learnedAt;
    fresh.sort(recentFirst);
    due.sort((a, b) => quiz[a.id].next.localeCompare(quiz[b.id].next));
    older.sort(recentFirst);
    return [...fresh, ...due, ...older];
  }

  function planQuizSlots(date = now(), prefs = settings()) {
    if (!prefs.quiz) return [];
    const pool = wordCards();
    const learnedIds = new Map(groups.map((level) => [level, new Set(state.learned[level])]));
    const learned = [];
    for (const card of pool) {
      const id = cardId(card);
      if (!learnedIds.get(card.level).has(id)) continue;
      const learnedAt = new Date(state.reviewStatus[id]?.learnedAt);
      learned.push({ card, id, learnedAt, learnedDay: Number.isNaN(learnedAt.getTime()) ? "" : dayKey(learnedAt) });
    }
    const quiz = readJson(quizKey, {});
    const answered = new Set(readJson(answeredKey, []));
    const used = new Set();
    const notifications = [];
    for (let offset = 0; offset < 3; offset++) {
      const day = offsetDay(date, offset);
      const candidates = quizCandidates(day, learned, quiz);
      for (const [slot, time] of slotTimes[prefs.quizCount].entries()) {
        const at = atTime(day, time);
        const key = `${dayKey(day)}#${slot}`;
        if (at.getTime() <= date.getTime() + 60000 || answered.has(key)) continue;
        for (const { id, card } of candidates) {
          if (used.has(id)) continue;
          used.add(id);
          const distractors = pickDistractors(card, pool);
          if (distractors.length !== 2) continue;
          const options = shuffle([card, ...distractors]);
          const notificationId = 2000 + offset * 10 + slot;
          const word = formatGermanEntry(card);
          notifications.push({
            id: notificationId,
            title: t("reminders.quizTitle"),
            body: t("reminders.quizBody", { word }),
            actionTypeId: "wq-" + notificationId,
            extra: {
              kind: "wordQuiz", key, cardId: id, level: card.level, word,
              optionIds: options.map(cardId),
              optionTexts: options.map((option) => option.lv),
              correctIndex: options.indexOf(card)
            },
            schedule: { at, allowWhileIdle: true }
          });
          break;
        }
      }
    }
    return notifications;
  }

  function hasCard(id) {
    return allEntries().some((card) => cardId(card) === id);
  }

  function applyAnswer(id, correct, key) {
    const answered = readJson(answeredKey, []);
    if (answered.includes(key)) return false;
    const date = now();
    const quiz = readJson(quizKey, {});
    const previous = quiz[id] || { step: 0, wrong: 0 };
    if (!correct) {
      quiz[id] = { step: 0, next: dayKey(offsetDay(date, 1)), done: false, wrong: (previous.wrong || 0) + 1 };
      if (hasCard(id)) updateProblemUnknown(id);
    } else if (previous.step === 3) {
      quiz[id] = { ...previous, done: true };
    } else {
      const interval = [3, 7, 30][previous.step];
      quiz[id] = { step: previous.step + 1, next: dayKey(offsetDay(date, interval)), done: false, wrong: previous.wrong || 0 };
    }
    store.setItem(quizKey, JSON.stringify(quiz));
    store.setItem(answeredKey, JSON.stringify([...answered, key].slice(-100)));
    return true;
  }

  async function scheduleNotifications() {
    const permission = await LN.checkPermissions();
    const { notifications: pending } = await LN.getPending();
    const own = pending
      .filter(({ id }) => (id >= 1000 && id <= 1099) || (id >= 2000 && id <= 2099))
      .map(({ id }) => ({ id }));
    if (own.length) await LN.cancel({ notifications: own });
    if (permission.display !== "granted" || planAgain) return;

    const prefs = settings();
    if (!prefs.daily && !prefs.quiz) return;
    if (window.Capacitor.getPlatform?.() === "android") {
      await LN.createChannel({ id: channelId, name: t("reminders.title"), importance: 4 });
    }
    const date = now();
    const quiz = wipingProgress ? [] : planQuizSlots(date, prefs);
    if (quiz.length) {
      await LN.registerActionTypes({
        types: quiz.map(({ actionTypeId, extra }) => ({
          id: actionTypeId,
          actions: extra.optionTexts.map((text, index) => ({
            id: "a" + index, title: shortLabel(text), foreground: true
          }))
        }))
      });
    }
    const notifications = [...planDaily(date, prefs), ...quiz].map((notification) => ({
      ...notification, channelId, smallIcon: "ic_stat_notify", autoCancel: true
    }));
    if (notifications.length && !planAgain) await LN.schedule({ notifications });
  }

  async function runPlan() {
    planning = true;
    try {
      do {
        planAgain = false;
        try {
          await scheduleNotifications();
        } catch (error) {
          warn(error);
        }
      } while (planAgain);
    } finally {
      planning = false;
      planPromise = undefined;
      finishPlan();
    }
  }

  function reschedule() {
    if (!native || !ready) return Promise.resolve();
    if (!planPromise) planPromise = new Promise((resolve) => { finishPlan = resolve; });
    if (planning) {
      planAgain = true;
    } else {
      clearTimeout(timer);
      timer = setTimeout(runPlan, 1000);
    }
    return planPromise;
  }

  function resetProgress() {
    wipingProgress = true;
    actionQueue.length = 0;
    for (const key of [quizKey, answeredKey, studyDateKey]) store.removeItem(key);
    return reschedule();
  }

  function refreshSettingsButton() {
    if (!native) return;
    const button = document.getElementById("remindersSettingsBtn");
    if (!button) return;
    const prefs = settings();
    const summary = [prefs.daily && prefs.dailyTime, prefs.quiz && `${prefs.quizCount}×`].filter(Boolean);
    button.hidden = false;
    document.getElementById("remindersSettingsLabel").textContent = t("reminders.title");
    document.getElementById("remindersSettingsState").textContent = summary.join(" · ") || t("reminders.off");
  }

  function openModal(id, title, content, afterClose) {
    const previousFocus = document.activeElement;
    const overlay = document.createElement("div");
    overlay.className = "modal-overlay reminders-overlay";
    overlay.id = id;
    overlay.innerHTML = `
      <div class="modal-backdrop" aria-hidden="true"></div>
      <section class="modal-content" role="dialog" aria-modal="true" aria-labelledby="${id}Title">
        <header class="modal-header">
          <h2 id="${id}Title">${escapeHtml(title)}</h2>
          <button type="button" class="modal-close" aria-label="${escapeHtml(t("buttons.close"))}">×</button>
        </header>
        ${content}
      </section>`;
    const closeButton = overlay.querySelector(".modal-close");
    const close = () => {
      overlay.remove();
      previousFocus?.focus();
      afterClose();
    };
    closeButton.addEventListener("click", close);
    overlay.querySelector(".modal-backdrop").addEventListener("click", close);
    overlay.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        event.stopPropagation();
        close();
      }
    });
    document.body.append(overlay);
    closeButton.focus();
    return { overlay, close };
  }

  function openSettings(intro = false) {
    if (!native || settingsModal || quizModal || wipingProgress) return;
    const label = (key) => escapeHtml(t("reminders." + key));
    const modal = openModal("remindersModal", t("reminders.title"), `
      <div class="reminders-body">
        ${intro ? `<p>${label("intro")}</p>` : ""}
        <label class="reminders-toggle"><input type="checkbox" name="daily"> ${label("dailyLabel")}</label>
        <label class="reminders-detail">${label("timeLabel")} <input type="time" name="dailyTime" required></label>
        <p class="reminders-hint">${label("dailyHint")}</p>
        <label class="reminders-toggle"><input type="checkbox" name="quiz"> ${label("quizLabel")}</label>
        <label class="reminders-detail">${label("quizCountLabel")}
          <select name="quizCount"><option value="1">1×</option><option value="3">3×</option><option value="5">5×</option></select>
        </label>
        <p class="reminders-hint">${label("quizHint")}</p>
        <p class="reminders-error" role="alert" hidden>${label("permissionDenied")}</p>
      </div>`, () => { settingsModal = undefined; });
    settingsModal = modal;
    const { overlay } = modal;
    const daily = overlay.querySelector('[name="daily"]');
    const dailyTime = overlay.querySelector('[name="dailyTime"]');
    const quiz = overlay.querySelector('[name="quiz"]');
    const quizCount = overlay.querySelector('[name="quizCount"]');
    const permissionError = overlay.querySelector(".reminders-error");
    const prefs = settings();
    daily.checked = prefs.daily;
    dailyTime.value = prefs.dailyTime;
    quiz.checked = prefs.quiz;
    quizCount.value = prefs.quizCount;

    function syncFields() {
      dailyTime.parentElement.hidden = !daily.checked;
      quizCount.parentElement.hidden = !quiz.checked;
    }
    syncFields();

    for (const toggle of [daily, quiz]) {
      toggle.addEventListener("change", async () => {
        permissionError.hidden = true;
        if (toggle.checked) {
          daily.disabled = quiz.disabled = true;
          try {
            let permission = await LN.checkPermissions();
            if (permission.display !== "granted") permission = await LN.requestPermissions();
            toggle.checked = permission.display === "granted";
          } catch (error) {
            warn(error);
            toggle.checked = false;
          } finally {
            daily.disabled = quiz.disabled = false;
          }
          permissionError.hidden = toggle.checked;
        }
        if (settingsModal !== modal) return;
        saveSettings({ [toggle.name]: toggle.checked });
        syncFields();
      });
    }
    dailyTime.addEventListener("change", () => {
      if (dailyTime.validity.valid) saveSettings({ dailyTime: dailyTime.value });
    });
    quizCount.addEventListener("change", () => saveSettings({ quizCount: Number(quizCount.value) }));
  }

  function maybeOfferSetup() {
    if (!native) return;
    const prefs = settings();
    if (prefs.promptShown || prefs.daily || prefs.quiz || settingsModal || quizModal || wipingProgress) return;
    saveSettings({ promptShown: true });
    openSettings(true);
  }

  function openQuiz(extra, choice) {
    const { cardId: id, key, level, word, optionTexts, correctIndex } = extra;
    settingsModal?.close();
    const modal = openModal("wordQuizModal", t("reminders.quizTitle"), `
      <div class="word-quiz-body">
        <p class="modal-word-with-badge word-quiz-word"><strong>${escapeHtml(word)}</strong>
          <span class="modal-level-badge">${escapeHtml(level)}</span></p>
        <p>${escapeHtml(t("reminders.quizQuestion"))}</p>
        <div class="word-quiz-options">
          ${optionTexts.map((text) => `<button type="button" class="word-quiz-option">${escapeHtml(text)}</button>`).join("")}
        </div>
        <div class="word-quiz-result" role="status"></div>
        <button type="button" class="word-quiz-continue" hidden>${escapeHtml(t("buttons.continue"))}</button>
      </div>`, () => {
      quizModal = undefined;
      processActions();
    });
    quizModal = modal;
    const options = Array.from(modal.overlay.querySelectorAll(".word-quiz-option"));
    const continueButton = modal.overlay.querySelector(".word-quiz-continue");
    const result = modal.overlay.querySelector(".word-quiz-result");
    const answer = (index) => {
      const correct = index === correctIndex;
      if (wipingProgress || !applyAnswer(id, correct, key)) {
        modal.close();
        return;
      }
      markStudiedToday();
      reschedule();
      if (typeof render === "function") render();
      for (const option of options) option.disabled = true;
      options[correctIndex].classList.add("word-quiz-correct");
      result.textContent = t(correct ? "reminders.quizCorrect" : "reminders.quizWrong", { answer: optionTexts[correctIndex] });
      if (!correct) {
        options[index].classList.add("word-quiz-wrong");
        if (hasCard(id)) {
          const note = document.createElement("p");
          note.textContent = t("reminders.quizWrongNote");
          result.append(note);
        }
      }
      continueButton.hidden = false;
      continueButton.focus();
    };
    options.forEach((option, index) => option.addEventListener("click", () => answer(index)));
    continueButton.addEventListener("click", modal.close);
    if (choice !== undefined) answer(choice);
  }

  function processActions() {
    if (!ready || quizModal || wipingProgress) return;
    while (actionQueue.length) {
      const { actionId, notification } = actionQueue.shift();
      const extra = notification?.extra;
      if (extra?.kind !== "wordQuiz" || !/^\d{4}-\d{2}-\d{2}#[0-4]$/.test(extra.key)) continue;
      if (readJson(answeredKey, []).includes(extra.key)) continue;
      if (typeof extra.cardId !== "string" || typeof extra.word !== "string" ||
          !Array.isArray(extra.optionTexts) || extra.optionTexts.length !== 3 ||
          !extra.optionTexts.every((text) => typeof text === "string") ||
          ![0, 1, 2].includes(extra.correctIndex)) continue;
      if (actionId === "tap" || /^a[0-2]$/.test(actionId)) {
        openQuiz(extra, actionId === "tap" ? undefined : Number(actionId[1]));
        return;
      }
    }
  }

  function onAppReady() {
    if (!native || ready) return;
    ready = true;
    refreshSettingsButton();
    document.getElementById("remindersSettingsBtn")?.addEventListener("click", () => openSettings());
    document.addEventListener("visibilitychange", reschedule);
    processActions();
    reschedule();
  }

  window.AppReminders = {
    onAppReady, reschedule, markStudiedToday, refreshSettingsButton, maybeOfferSetup, resetProgress,
    _test: {
      dayKey, meanings, kind, shortLabel, pickDistractors, planQuizSlots, planDaily, applyAnswer,
      setNow(date) { testNow = date; }
    }
  };

  if (native) {
    try {
      Promise.resolve(LN.addListener("localNotificationActionPerformed", (event) => {
        actionQueue.push(event);
        processActions();
      })).catch(warn);
    } catch (error) {
      warn(error);
    }
  }
})();
