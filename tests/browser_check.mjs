import assert from "node:assert/strict";
import fs from "node:fs";
import { chromium } from "playwright";

const url = process.env.TEST_URL || "http://localhost:5173/";
const key = "vatly1-study-v1";
const banks = JSON.parse(fs.readFileSync(new URL("../src/questions.json", import.meta.url)));
const exams = JSON.parse(fs.readFileSync(new URL("../src/exams.json", import.meta.url)));
const questions = new Map(banks.flatMap((bank) => bank.questions).map((q) => [q.id, q]));
fs.mkdirSync("test-results", { recursive: true });
const browser = await chromium.launch({
  headless: true,
  ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : { channel: "chrome" }),
  args: ["--no-sandbox"],
});

try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.emulateMedia({ reducedMotion: "reduce" });
  const errors = [];
  const failedAssets = [];
  page.on("pageerror", (error) => errors.push(error.message));
  page.on("response", (response) => {
    if (response.url().startsWith(url) && response.status() >= 400) failedAssets.push(response.url());
  });
  const stored = () => page.evaluate((name) => JSON.parse(localStorage.getItem(name)), key);
  const home = () => page.locator('.nav-item[data-view="home"]').click();
  const open = async () => { await page.goto(url); await page.waitForLoadState("networkidle"); };
  const resume = async () => {
    await page.reload();
    await page.getByRole("button", { name: "Tiếp tục làm bài", exact: true }).click();
  };
  const finish = async () => {
    await page.locator('[data-action="submit"]').click();
    await page.locator('[data-action="finish"]').click();
    await page.locator('.score-ring').waitFor();
  };
  await open();
  assert.equal(await page.title(), "Vật lý 1 • Góc ôn tập");
  assert.equal(await page.locator('.chapter-card').count(), banks.length);
  assert.equal(await page.locator('.exam-card').count(), exams.length);
  assert.equal((await page.request.get(new URL('de-minh-hoa.pdf', url).href)).status(), 200);
  await page.locator('#search').fill('nhiet');
  assert.equal(await page.locator('.chapter-card').count(), 1);
  await page.locator('#search').fill('khong-co-chu-de');
  assert.equal(await page.locator('.chapter-card').count(), 0);
  await page.locator('#search').fill('');
  await page.evaluate(() => scrollTo(0, 0));
  await page.screenshot({ path: 'test-results/desktop.png', fullPage: true });

  await page.locator('.chapter-card[data-chapter="02"]').click();
  let state = await stored();
  const energyCount = banks.find((bank) => bank.id === '02').questions.length;
  assert.equal(state.session.ids.length, energyCount);
  assert.equal(state.session.mode, 'practice');
  const firstId = state.session.ids[0];
  const wrong = (questions.get(firstId).answer + 1) % 4;
  assert.equal(await page.locator('.explanation').count(), 0);
  await page.locator(`[data-action="answer"][data-answer="${wrong}"]`).click();
  assert.equal(await page.locator('.option.correct').count(), 1);
  assert.equal(await page.locator('.option.incorrect').count(), 1);
  assert.equal(await page.locator('.option:not([disabled])').count(), 0);
  assert.equal((await stored()).progress[firstId].correct, false);
  await page.locator('[data-action="bookmark"]').click();
  await page.locator('[data-action="flag"]').click();
  await resume();
  assert.equal(await page.locator('.explanation').count(), 1);
  assert.equal(await page.locator('.map-cell.flagged').count(), 1);
  assert.ok((await stored()).bookmarks.includes(firstId));
  await page.locator('[data-action="next"]').click();
  await resume();
  assert.equal((await stored()).session.index, 1);
  await finish();
  state = await stored();
  assert.equal(state.history.at(-1).wrong, 1);
  assert.equal(state.history.at(-1).skipped, energyCount - 1);
  await page.locator('[data-action="retry"]').click();
  assert.equal((await stored()).session.ids.length, energyCount);
  await page.locator('.nav-item[data-view="saved"]').click();
  assert.equal(await page.locator('.list-card').count(), 1);
  await page.locator('[data-action="single"]').click();
  await page.locator(`[data-action="answer"][data-answer="${questions.get(firstId).answer}"]`).click();
  assert.equal((await stored()).progress[firstId].correct, true);
  await page.locator('.nav-item[data-view="wrong"]').click();
  assert.equal(await page.locator('.list-card').count(), 0);

  await home();
  await page.locator('[data-action="start-exam"][data-exam="de-02"]').click();
  state = await stored();
  assert.deepEqual(state.session.ids, exams[1].questionIds);
  assert.equal(state.session.label, 'Đề ôn số 02');
  assert.equal(state.session.deadline - state.session.started, 60 * 60000);
  const deadline = state.session.deadline;
  const correct = questions.get(state.session.ids[0]).answer;
  await page.locator(`[data-action="answer"][data-answer="${(correct + 1) % 4}"]`).click();
  await page.locator(`[data-action="answer"][data-answer="${correct}"]`).click();
  assert.equal(await page.locator('.explanation').count(), 0);
  assert.equal(await page.locator('.option:not([disabled])').count(), 4);
  await resume();
  assert.equal((await stored()).session.deadline, deadline);
  assert.equal(await page.locator('.option.selected').count(), 1);

  for (const [index, id] of exams[1].questionIds.entries()) {
    await page.locator(`[data-action="jump"][data-index="${index}"]`).click();
    await page.locator(`[data-action="answer"][data-answer="${questions.get(id).answer}"]`).click();
    assert.equal(await page.locator('.katex-error').count(), 0);
    assert.equal(await page.locator('.explanation').count(), 0);
  }
  await page.screenshot({ path: 'test-results/quiz.png', fullPage: true });
  await finish();
  assert.equal((await stored()).history.at(-1).percent, 100);
  assert.equal((await stored()).history.at(-1).correct, 25);
  await page.locator('[data-action="review"]').first().click();
  assert.equal(await page.locator('.explanation').count(), 1);
  assert.ok(await page.locator('.katex').count() > 0);
  for (const width of [320, 390, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `Quiz overflow at ${width}`);
    if (width === 390) await page.screenshot({ path: 'test-results/mobile-quiz.png', fullPage: true });
  }

  await home();
  await page.locator('.hero [data-action="configure"][data-mode="exam"]').click();
  assert.equal(await page.locator('[name="count"]').inputValue(), '25');
  assert.equal(await page.locator('[name="duration"]').inputValue(), '60');
  await page.locator('[name="chapter"]').selectOption('01');
  await page.locator('[name="section"]').selectOption('1');
  await page.locator('#config-form [type="submit"]').click();
  assert.equal((await stored()).session.ids.length, 3);
  await home();

  await page.locator('[data-action="start-exam"][data-exam="de-03"]').click();
  await page.evaluate((name) => {
    const value = JSON.parse(localStorage.getItem(name));
    value.session.deadline = Date.now() - 1000;
    localStorage.setItem(name, JSON.stringify(value));
  }, key);
  await page.reload();
  await page.locator('.score-ring').waitFor();
  assert.ok((await stored()).session.finished);
  assert.equal((await stored()).history.at(-1).skipped, 25);
  await home();
  await page.locator('[data-action="start-exam"][data-exam="de-04"]').click();
  assert.deepEqual((await stored()).session.ids, exams[3].questionIds);
  for (const [index, id] of exams[3].questionIds.entries()) {
    await page.locator(`[data-action="jump"][data-index="${index}"]`).click();
    await page.locator(`[data-action="answer"][data-answer="${questions.get(id).answer}"]`).click();
    assert.equal(await page.locator('.katex-error').count(), 0);
  }
  await finish();
  assert.equal((await stored()).history.at(-1).correct, 25);
  for (const exam of exams.slice(4)) {
    await home();
    await page.locator(`[data-action="start-exam"][data-exam="${exam.id}"]`).click();
    assert.deepEqual((await stored()).session.ids, exam.questionIds);
    for (const [index, id] of exam.questionIds.entries()) {
      assert.equal(questions.get(id).section, 2);
      await page.locator(`[data-action="jump"][data-index="${index}"]`).click();
      await page.locator(`[data-action="answer"][data-answer="${questions.get(id).answer}"]`).click();
      assert.equal(await page.locator('.katex-error').count(), 0);
    }
    await finish();
    assert.equal((await stored()).history.at(-1).correct, 25);
    await page.locator('[data-action="review"]').first().click();
    assert.equal(await page.locator('.explanation').count(), 1);
  }
  await page.locator('.nav-item[data-view="history"]').click();
  assert.equal(await page.locator('.history-card').count(), exams.length);
  await home();
  for (const width of [320, 390, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `Home overflow at ${width}`);
    if (width === 390) {
      await page.evaluate(() => scrollTo(0, 0));
      await page.screenshot({ path: 'test-results/mobile.png', fullPage: true });
    }
  }
  assert.deepEqual(errors, []);
  assert.deepEqual(failedAssets, []);
  console.log('PASS: topics, fixed/custom exams, grading, math, resume, bookmarks, flags, retry, history, auto-submit and five responsive widths.');
} finally {
  await browser.close();
}
