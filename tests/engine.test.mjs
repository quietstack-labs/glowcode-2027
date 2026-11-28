import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const Engine = require('../site/engine.js');

test('all 8 archetypes are defined with bilingual copy and 3 hex swatches', () => {
  assert.equal(Engine.ARCHETYPES.length, 8);
  for (const a of Engine.ARCHETYPES) {
    assert.ok(a.id && a.code);
    assert.ok(a.name.en && a.name.ko);
    assert.ok(a.tagline.en && a.tagline.ko);
    assert.equal(a.palette.length, 3);
    assert.equal(a.levers.en.length, 3);
    assert.equal(a.levers.ko.length, 3);
    for (const hex of a.palette) {
      assert.match(hex, /^#[0-9A-Fa-f]{6}$/);
    }
  }
});

test('all 8 archetypes are reachable through valid user diagnostic inputs', () => {
  const combos = [
    { goal: 'debloat', vibe: 'quiet', bottleneck: 'style', contrast: 'high', timeBudget: '30' }, // sculptor
    { goal: 'skin', vibe: 'warm', bottleneck: 'skin', contrast: 'soft', timeBudget: '30' }, // glass
    { goal: 'presence', vibe: 'editorial', bottleneck: 'style', contrast: 'high', timeBudget: '30' }, // editorial
    { goal: 'recomp', vibe: 'athletic', bottleneck: 'posture', contrast: 'medium', timeBudget: '60' }, // kinetic
    { goal: 'skin', vibe: 'warm', bottleneck: 'style', contrast: 'soft', timeBudget: '30' }, // golden
    { goal: 'presence', vibe: 'quiet', bottleneck: 'consistency', contrast: 'medium', timeBudget: '15' }, // architect
    { goal: 'debloat', vibe: 'athletic', bottleneck: 'bloat', contrast: 'medium', timeBudget: '15' }, // reset
    { goal: 'presence', vibe: 'editorial', bottleneck: 'consistency', contrast: 'medium', timeBudget: '60' } // icon
  ];
  const seen = new Set(combos.map((c) => Engine.diagnose(c).archetype.id));
  assert.equal(seen.size, 8, `Expected 8 reachable archetypes, got: ${[...seen].join(', ')}`);
});

test('readiness score stays within [74, 97] and rises with better habits', () => {
  const low = Engine.diagnose({ timeBudget: '15', wakeHabit: 'late', goal: 'skin', bottleneck: 'style' });
  const high = Engine.diagnose({ timeBudget: '60', wakeHabit: 'early', goal: 'debloat', bottleneck: 'bloat' });
  assert.ok(low.readinessScore >= 74 && low.readinessScore <= 97);
  assert.ok(high.readinessScore >= 74 && high.readinessScore <= 97);
  assert.ok(high.readinessScore > low.readinessScore);
});

test('private Mifflin-St Jeor macro calculator works and stays strictly off share payload', () => {
  const res = Engine.diagnose({
    goal: 'recomp',
    vibe: 'athletic',
    bottleneck: 'posture',
    handle: '@alexglow',
    heightCm: 175,
    weightKg: 72,
    age: 29,
    sex: 'male',
    activity: 'moderate'
  });
  assert.equal(res.privatePlan.personalized, true);
  assert.ok(res.privatePlan.caloriesTarget >= 1500 && res.privatePlan.caloriesTarget <= 3500);
  assert.equal(res.privatePlan.proteinGrams, Math.round(72 * 1.8));
  assert.ok(res.privatePlan.waterLiters >= 2.0 && res.privatePlan.waterLiters <= 3.8);

  const shareQuery = Engine.encodeShareParams(res, 'ko');
  assert.ok(!shareQuery.includes('72'), 'weight must never appear in share link');
  assert.ok(!shareQuery.includes('175'), 'height must never appear in share link');
  assert.ok(!shareQuery.includes('29'), 'age must never appear in share link');
  assert.ok(!shareQuery.includes(String(res.privatePlan.caloriesTarget)), 'calories must never appear in share link');

  const decoded = Engine.decodeShareParams(shareQuery);
  assert.equal(decoded.archetype.id, res.archetype.id);
  assert.equal(decoded.readinessScore, res.readinessScore);
  assert.equal(decoded.handle, '@alexglow');
  assert.equal(decoded.lang, 'ko');
});

test('invalid share query returns null safely', () => {
  assert.equal(Engine.decodeShareParams('?a=unknown_id&s=99'), null);
  assert.equal(Engine.decodeShareParams(''), null);
});

test('handle sanitization strips HTML characters and caps length', () => {
  const res = Engine.diagnose({ handle: '  <script>alert("x")</script>very_long_handle_name  ' });
  assert.ok(!res.handle.includes('<'));
  assert.ok(!res.handle.includes('>'));
  assert.ok(res.handle.length <= 26);
});
