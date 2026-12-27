import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import katex from "katex";
import { selectQuestions, getExamQuestions, grade, remainingSeconds, shuffle } from "../src/quiz.js";

const read = (name) => JSON.parse(fs.readFileSync(new URL(name, import.meta.url)));
const banks = read("../src/questions.json");
const exams = read("../src/exams.json");
const cases = read("./physics-cases.json");
const questions = banks.flatMap((bank) => bank.questions.map((q) => ({ ...q, chapterId: bank.id })));
const byId = new Map(questions.map((q) => [q.id, q]));
const format = (value) => Number(value.toFixed(2)).toString().replace(".", ",");

test("75 questions in five topics have unique IDs, four distinct choices and explanations", () => {
  assert.equal(banks.length, 5);
  assert.deepEqual(banks.map((bank) => bank.questions.length), [12, 21, 18, 9, 15]);
  assert.equal(questions.length, 75);
  assert.equal(byId.size, 75);
  assert.equal(new Set(questions.map((q) => q.prompt)).size, 75);
  for (const q of questions) {
    assert.equal(q.options.length, 4);
    assert.equal(new Set(q.options).size, 4);
    assert.ok(q.options.every(Boolean));
    assert.ok(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4);
    assert.ok(q.prompt && q.explanation.length > 60);
    assert.ok([1, 2].includes(q.section));
  }
});

test("each fixed exam preserves all 25 archetypes in reference order and lasts 60 minutes", () => {
  const used = [];
  assert.equal(exams.length, 3);
  for (const [index, exam] of exams.entries()) {
    assert.equal(exam.duration, 60);
    assert.equal(exam.questionIds.length, 25);
    assert.equal(new Set(exam.questionIds).size, 25);
    const selected = getExamQuestions(questions, exam);
    const metadata = cases.filter((q) => q.exam === index + 1);
    assert.deepEqual(selected.map((q) => q.id), metadata.map((q) => q.id));
    assert.deepEqual(metadata.map((q) => q.sourceNumber), Array.from({ length: 25 }, (_, i) => i + 1));
    assert.equal(new Set(metadata.map((q) => q.kind)).size, 25);
    assert.equal(new Set(selected.map((q) => q.chapterId)).size, 5);
    used.push(...exam.questionIds);
  }
  assert.equal(new Set(used).size, 75);
  assert.throws(() => getExamQuestions(questions, { questionIds: ["missing"] }));
});

// Recompute answers independently of the generator, using SI units.
const calculations = {
  spring_amplitude: ({ m, k, v }) => Math.sqrt(m * v ** 2 / k) * 100,
  average_velocity: ({ x0, b, t }) => ((x0 - b * t ** 3) - x0) / t,
  adiabatic_temperature: ({ temp, vi, vf }) => temp * Math.pow(vi / vf, 7 / 5 - 1),
  spring_work: ({ k, xi, xf }) => ((k * xi + k * xf) / 2) * (xi - xf),
  carnot: ({ hot, cold }) => ((hot - cold) / hot) * 100,
  free_fall_energy: ({ m, h }) => m * 10 * (h / 2) + m * (2 * 10 * (h / 2)) / 2,
  train_work: ({ mass, v1, v2 }) => (mass * 1000 * (v2 - v1) * (v2 + v1)) / (2 * 3.6 ** 2 * 1e6),
  ideal_gas_temperature: ({ n, pressure, volume }) => (pressure * 101325 * volume * 1e-3) / (n * 8.315) - 273.15,
  rotational_energy: ({ inertia, omega }) => inertia * omega ** 2 / 2,
  torque: ({ mass, radius, alpha }) => (mass * radius ** 2 / 2) * alpha,
  average_angular_speed: ({ a, b, t1, t2 }) => ((a * t2 - b * t2 ** 2) - (a * t1 - b * t1 ** 2)) / (t2 - t1),
  engine_efficiency: ({ qhot, qcold }) => (1 - qcold / qhot) * 100,
  spring_potential: ({ k, x }) => k * x ** 2 * 500,
  isothermal_pressure: ({ p1, v1, v2 }) => (p1 * v1) / (v2 * 1000),
  isobaric_heat: ({ n, t1, t2 }) => n * 2.5 * 8.315 * (t2 - t1) + n * 8.315 * (t2 - t1),
  instant_angular_speed: ({ a, b, t }) => Math.abs(2 * a * t - b),
  dot_product_work: ({ fx, fy, sx, sy }) => fx * sx + fy * sy,
};

for (const [kind, calculate] of Object.entries(calculations)) {
  test(`independent physics calculation: ${kind}`, () => {
    const examples = cases.filter((q) => q.kind === kind);
    assert.equal(examples.length, 3);
    for (const sample of examples) {
      const { parameters, value, unit } = sample.verification;
      const expected = calculate(parameters);
      assert.ok(Math.abs(value - expected) < 1e-7, `${sample.id}: ${value} vs ${expected}`);
      const q = byId.get(sample.id);
      assert.equal(q.options[q.answer], `${format(expected)} ${unit}`);
    }
  });
}

test("vector derivatives, integrals and eliminating time give the displayed answer", () => {
  for (const sample of cases) {
    const p = sample.verification;
    const q = byId.get(sample.id);
    const answer = q.options[q.answer];
    if (sample.kind === "vector_velocity") {
      assert.equal(answer, `$\\vec v=${format(2 * p.a * p.t)}\\vec i-${p.d}\\vec j$ cm/s`);
    } else if (sample.kind === "angular_position") {
      assert.equal(answer, `$\\theta=${p.a / 2}t^2-${p.b}t+${p.theta0}$ rad`);
    } else if (sample.kind === "trajectory") {
      assert.equal(answer, `$y=${format(p.by / p.ax)}x-${format(p.cy / p.ax ** 3)}x^3$`);
      for (const t of [0, 1, 2]) {
        const x = p.ax * t;
        assert.equal((p.by / p.ax) * x - (p.cy / p.ax ** 3) * x ** 3, p.by * t - p.cy * t ** 3);
      }
    }
  }
});

test("conversion preserves prompts, choices and answer positions", () => {
  for (const sample of cases) {
    const q = byId.get(sample.id);
    assert.equal(q.prompt, sample.prompt);
    assert.deepEqual(q.options, sample.options);
    assert.equal(q.answer, sample.answer);
    assert.equal(q.explanation, sample.explanation);
  }
});

test("every formula in all 75 questions and explanations is valid KaTeX", () => {
  let count = 0;
  for (const q of questions) {
    for (const text of [q.prompt, ...q.options, q.explanation]) {
      for (const match of text.matchAll(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g)) {
        assert.doesNotThrow(() => katex.renderToString(match[1] || match[2], { throwOnError: true, strict: "ignore" }), q.id);
        count++;
      }
    }
  }
  assert.ok(count > 0);
});

test("chapter, section, collection and count filters work together", () => {
  const selected = selectQuestions(questions, { chapters: ["01"], section: "2", count: 5, random: false });
  assert.equal(selected.length, 5);
  assert.ok(selected.every((q) => q.chapterId === "01" && q.section === 2));
  const ids = ["01-1", "02-3"];
  assert.equal(selectQuestions(questions, { ids, count: "all" }).length, 2);
  assert.equal(selectQuestions(questions, { ids: [], count: "all" }).length, 0);
});

test("grading distinguishes incorrect and unanswered choices, including option A", () => {
  assert.deepEqual(grade([{ id: "a", answer: 0 }, { id: "b", answer: 2 }, { id: "c", answer: 3 }], { a: 0, b: 1 }),
    { correct: 1, answered: 2, wrong: 1, skipped: 1, total: 3, percent: 33 });
});

test("shuffle preserves source and deadline never becomes negative", () => {
  const source = [1, 2, 3, 4];
  const shuffled = shuffle(source, () => 0);
  assert.deepEqual(source, [1, 2, 3, 4]);
  assert.deepEqual([...shuffled].sort(), source);
  assert.notDeepEqual(shuffled, source);
  assert.equal(remainingSeconds(60000, 1000), 59);
  assert.equal(remainingSeconds(60000, 59999), 1);
  assert.equal(remainingSeconds(60000, 61000), 0);
});
