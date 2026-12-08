"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "../reminders.js"), "utf8");
const idFor = (card) => `${card.level}:${card.de}`;
const word = (de, lv, extra) => ({ de, lv, level: "A1", type: "word", de_article: "der", ...extra });
const yesterday = word("Hund", "suns • suņuks");
const twoDaysAgo = word("Fisch", "zivs");
const due = word("Vogel", "putns");
const older = word("Tiger", "tīģeris");
const tooOld = word("Bär", "lācis");
const hidden = word("Fuchs", "lapsa", { hidden: true });
const sentence = word("Das ist ein Hund.", "Tas ir suns.", { type: "sentence" });
const verbTable = word("laufen", "skriet", { type: "verb" });
const studied = [yesterday, twoDaysAgo, due, older, tooOld, hidden, sentence, verbTable];
const entries = [
  ...studied,
  word("Baum", "koks, ozols"),
  word("Wald", "mežs / koks"),
  word("Tisch", "galds"),
  word("Stuhl", "krēsls"),
  word("Hündchen", "suņuks"),
  word("denken", "domāt", { de_article: undefined }),
  word("gehen", "iet", { de_article: undefined }),
  word("Kühlschrank", "ledusskapis", { level: "A2" })
];
const previousDates = [9, 8, 4, 5, -10, 9, 9, 9];
const localDate = (day, hour = 8, minute = 0) => new Date(2026, 11, day, hour, minute);

function fixture(platform = "android") {
  const values = new Map();
  const calls = [];
  const problems = [];
  const callbacks = new Map();
  let granted = true;
  let pending = [{ id: 1002 }, { id: 2003 }, { id: 77 }];
  let nextTimer = 0;
  let actionListener;
  const plugin = {
    addListener(event, callback) {
      assert.equal(event, "localNotificationActionPerformed");
      actionListener = callback;
    },
    async checkPermissions() {
      return { display: granted ? "granted" : "denied" };
    },
    async getPending() {
      return { notifications: pending };
    },
    async cancel({ notifications }) {
      calls.push(["cancel", notifications]);
      pending = pending.filter((item) => !notifications.some(({ id }) => id === item.id));
    },
    async createChannel(channel) {
      calls.push(["channel", channel]);
    },
    async registerActionTypes({ types }) {
      calls.push(["actions", types]);
    },
    async schedule({ notifications }) {
      calls.push(["schedule", notifications]);
      pending.push(...notifications);
    }
  };
  const window = {
    Capacitor: { isNativePlatform: () => platform !== "web", getPlatform: () => platform, Plugins: { LocalNotifications: plugin } }
  };
  const document = { getElementById: () => null, addEventListener: (event, callback) => callbacks.set(event, callback) };
  const sandbox = {
    window, document, console, Date,
    setTimeout(callback) {
      const id = ++nextTimer;
      callbacks.set(id, callback);
      return id;
    },
    clearTimeout(id) { callbacks.delete(id); },
    store: {
      getItem: (key) => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value),
      removeItem: (key) => values.delete(key)
    },
    state: {
      learned: { A1: studied.map(idFor) },
      reviewStatus: Object.fromEntries(studied.map((card, index) => [
        idFor(card), { learnedAt: localDate(previousDates[index]).toISOString() }
      ]))
    },
    groups: ["A1", "A2", "B1", "B2", "C1", "C2", "Sätze"],
    allEntries: () => entries,
    cardId: idFor,
    isUnwantedCard: (card) => Boolean(card.hidden),
    formatGermanEntry: (card) => [card.de_article, card.de].filter(Boolean).join(" "),
    updateProblemUnknown: (id) => problems.push(id),
    t: (key, params) => params?.word || key
  };
  values.set("deLvReminderSettings", JSON.stringify({ daily: true, quiz: true, quizCount: 5 }));
  values.set("deLvWordQuiz", JSON.stringify({ [idFor(due)]: { step: 1, next: "2026-12-10", done: false, wrong: 0 } }));
  vm.runInNewContext(source, sandbox, { filename: "reminders.js" });
  const app = window.AppReminders;
  app._test.setNow(localDate(10));
  return {
    app, values, callbacks, calls, problems,
    listener: actionListener,
    denyPermission() { granted = false; },
    async flushTimer() {
      const timers = Array.from(callbacks.keys()).filter((key) => typeof key === "number");
      assert.equal(timers.length, 1, "Planning calls should share one debounce timer");
      const [id] = timers;
      const callback = callbacks.get(id);
      callbacks.delete(id);
      await callback();
    }
  };
}

async function main() {
  const { app, values, calls, problems, listener, callbacks, denyPermission, flushTimer } = fixture();
  const { dayKey, meanings, kind, shortLabel, pickDistractors, planQuizSlots, planDaily, applyAnswer, setNow } = app._test;
  assert.equal(typeof listener, "function", "Register native listener before app boot");
  listener({ actionId: "tap", notification: { extra: { kind: "daily" } } });
  assert.equal(dayKey(localDate(10, 23, 45)), "2026-12-10");
  assert.equal(dayKey(localDate(10, 0, 15)), "2026-12-10");
  assert.equal(shortLabel("aiziet pakaļ • atnest"), "aiziet pakaļ");
  assert.equal(shortLabel("ā".repeat(34)), "ā".repeat(29) + "…");
  assert.equal(kind(word("sich setzen", "apsēsties", { de_article: undefined })), "verb");
  assert.ok(pickDistractors(yesterday).every((card) => kind(card) === "noun"));

  const quizPlan = planQuizSlots();
  const dailyPlan = planDaily();
  assert.equal(dailyPlan.length, 14);
  assert.deepEqual(Array.from(quizPlan, (item) => item.extra.cardId), [yesterday, twoDaysAgo, due, older].map(idFor));
  assert.equal(quizPlan[0].body, "der Hund");
  assert.ok(dailyPlan.every(({ id }) => id >= 1000 && id <= 1013));
  assert.ok(quizPlan.every(({ id }) => id >= 2000 && id <= 2025));
  assert.ok(quizPlan.length + dailyPlan.length <= 29);
  for (const { extra } of quizPlan) {
    assert.equal(new Set(extra.optionIds).size, 3);
    assert.equal(new Set(extra.optionTexts).size, 3);
    assert.equal(extra.optionIds[extra.correctIndex], extra.cardId);
    assert.equal(extra.optionTexts[extra.correctIndex], entries.find((card) => idFor(card) === extra.cardId).lv);
    const optionParts = extra.optionTexts.flatMap((option) => [...new Set(meanings(option))]);
    assert.equal(new Set(optionParts).size, optionParts.length);
  }
  for (const [quizCount, hour, minute] of [[1, 12, 0], [3, 10, 0], [5, 9, 0]]) {
    const [first] = planQuizSlots(localDate(10), { quiz: true, quizCount });
    assert.equal(first.schedule.at.getHours(), hour);
    assert.equal(first.schedule.at.getMinutes(), minute);
  }

  setNow(localDate(10, 14));
  assert.ok(planQuizSlots().every(({ id }) => id >= 2003));
  setNow(localDate(10, 8, 59));
  assert.equal(planQuizSlots()[0].id, 2001, "Skip slots exactly one minute away");
  app.markStudiedToday();
  assert.equal(values.get("deLvLastStudyDate"), "2026-12-10");
  assert.equal(planDaily()[0].id, 1001);

  const getReview = (card) => JSON.parse(values.get("deLvWordQuiz"))[idFor(card)];
  const reviewDays = [10, 13, 20, 50];
  const nextDates = ["2026-12-13", "2026-12-20", "2027-01-19"];
  for (const [index, day] of reviewDays.entries()) {
    setNow(localDate(day));
    const key = dayKey(localDate(day)) + "#0";
    assert.equal(applyAnswer(idFor(yesterday), true, key), true);
    assert.equal(applyAnswer(idFor(yesterday), true, key), false, "Ignore a repeated action");
    const review = getReview(yesterday);
    assert.equal(review.step, Math.min(index + 1, 3));
    assert.equal(review.done, index === 3);
    if (!review.done) assert.equal(review.next, nextDates[index]);
  }

  setNow(localDate(10));
  assert.equal(applyAnswer(idFor(due), false, "2026-12-10#1"), true);
  assert.deepEqual(getReview(due), { step: 0, next: "2026-12-11", done: false, wrong: 1 });
  assert.deepEqual(problems, [idFor(due)]);
  assert.equal(applyAnswer("A1:missing", false, "2026-12-10#2"), true);
  assert.deepEqual(problems, [idFor(due)]);
  assert.ok(planQuizSlots().every(({ extra }) => !["2026-12-10#0", "2026-12-10#1", "2026-12-10#2"].includes(extra.key)));

  app.onAppReady();
  const planning = app.reschedule();
  assert.equal(app.reschedule(), planning);
  assert.equal(callbacks.has("visibilitychange"), true);
  await flushTimer();
  await planning;
  assert.deepEqual(Array.from(calls[0][1], ({ id }) => id), [1002, 2003]);
  assert.deepEqual(calls.map(([method]) => method), ["cancel", "channel", "actions", "schedule"]);
  const types = calls[2][1];
  const scheduled = calls[3][1];
  for (const notification of scheduled.filter(({ actionTypeId }) => actionTypeId)) {
    const type = types.find(({ id }) => id === notification.actionTypeId);
    assert.deepEqual(Array.from(type.actions, ({ id }) => id), ["a0", "a1", "a2"]);
    assert.ok(type.actions.every(({ foreground }) => foreground));
  }

  denyPermission();
  calls.length = 0;
  callbacks.get("visibilitychange")();
  await flushTimer();
  assert.deepEqual(calls.map(([method]) => method), ["cancel"]);
  const wiping = app.resetProgress();
  await flushTimer();
  await wiping;
  assert.equal(values.has("deLvLastStudyDate"), false);
  assert.equal(values.has("deLvWordQuiz"), false);
  assert.equal(values.has("deLvWordQuizAnswered"), false);
  assert.equal(values.has("deLvReminderSettings"), true);

  const web = fixture("web");
  web.app.onAppReady();
  web.app.markStudiedToday();
  await web.app.reschedule();
  assert.equal(web.listener, undefined);
  assert.equal(web.values.has("deLvLastStudyDate"), false);
  assert.equal(web.calls.length, 0);
  assert.equal(web.callbacks.size, 0);

  console.log("OK");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
