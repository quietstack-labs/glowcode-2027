(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.GlowCodeEngine = factory();
  }
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const ARCHETYPES = [
    {
      id: 'sculptor',
      code: 'GC-01',
      name: { en: 'Quiet Luxury Sculptor', ko: '콰이어트 럭셔리 스컬프터' },
      tagline: {
        en: 'Sharp jawline, zero visual noise, effortless presence.',
        ko: '선명한 윤곽, 군더더기 없는 무드, 절제된 존재감.'
      },
      paletteName: { en: 'Espresso · Alabaster · Warm Bronze', ko: '에스프레소 · 알라바스터 · 웜 브론즈' },
      palette: ['#1C1917', '#EAE3D5', '#8E6B4F'],
      traits: {
        en: ['Low-bloat facial definition', 'Structured neutral wardrobe', 'Calm, unhurried posture'],
        ko: ['부기 없는 또렷한 얼굴선', '정돈된 뉴트럴 톤 스타일링', '여유롭고 곧은 바디 포스처']
      },
      levers: {
        en: [
          'AM 6-minute cold-water + lymphatic jawline sweep before caffeine',
          '3,200mg+ potassium & evening sodium cap after 19:00 for crisp morning features',
          'Neck-lengthening chin-tuck drill (3×12 daily) + structured shoulder tailoring'
        ],
        ko: [
          '기상 직후 카페인 전 6분 냉수·림프 턱선 순환 루틴',
          '칼륨 섭취 강화 + 오후 7시 이후 나트륨 컷으로 아침 얼굴 윤곽 정리',
          '하루 3×12 턱 당기기·목선 교정 + 어깨선이 살아나는 테일러드 실루엣'
        ]
      },
      shift14: {
        en: 'Day 3: morning eye/jaw puffiness drops · Day 9: neckline & posture sharpen · Day 14: clean editorial silhouette',
        ko: '3일차: 아침 눈·턱 부기 완화 · 9일차: 목선·자세 라인 정리 · 14일차: 선명한 에디토리얼 실루엣'
      },
      bestMatch: { en: 'Editorial Contrast & Monochrome Architect', ko: '하이 콘트라스트 & 모노크롬 아키텍트' }
    },
    {
      id: 'glass',
      code: 'GC-02',
      name: { en: 'Glass-Skin Minimalist', ko: '글래스 스킨 미니멀리스트' },
      tagline: {
        en: 'Luminous skin barrier, rested eyes, clean soft-focus aura.',
        ko: '투명하게 빛나는 피부 장벽, 맑은 눈매, 깨끗한 아우라.'
      },
      paletteName: { en: 'Charcoal Silk · Ivory Dew · Soft Rose', ko: '차콜 실크 · 아이보리 듀 · 소프트 로즈' },
      palette: ['#2D2A26', '#F3EDE4', '#C79A85'],
      traits: {
        en: ['Barrier-first 3-step skincare', 'Hydration & glycemic calm', 'Natural daylight photogenicity'],
        ko: ['장벽 중심 3단계 미니멀 스킨케어', '수분·혈당 안정으로 피부결 정돈', '자연광에서 가장 돋보이는 맑은 인상']
      },
      levers: {
        en: [
          'Strip actives down to gentle cleanse + ceramide barrier + SPF 50 every morning',
          'Cut liquid sugar & late dairy for 14 days to calm micro-inflammation',
          '2.4L mineral-balanced hydration + 45-minute pre-sleep blue-light cutoff'
        ],
        ko: [
          '과한 성분 줄이고 저자극 세안 + 세라마이드 장벽 + 매일 아침 SPF 50 고정',
          '14일간 액상과당·야식 유제품 컷으로 미세 염증·피부 붉은기 진정',
          '미네랄 수분 2.4L + 취침 45분 전 블루라이트 차단으로 피부 회복 극대화'
        ]
      },
      shift14: {
        en: 'Day 4: oil-water balance stabilizes · Day 10: texture & redness calm · Day 14: natural reflective glow',
        ko: '4일차: 유수분 밸런스 안정 · 10일차: 피부결·붉은기 진정 · 14일차: 자연광에서 살아나는 광채'
      },
      bestMatch: { en: 'Golden-Hour Muse & Quiet Luxury Sculptor', ko: '골든아워 뮤즈 & 콰이어트 럭셔리 스컬프터' }
    },
    {
      id: 'editorial',
      code: 'GC-03',
      name: { en: 'High-Contrast Editorial', ko: '하이 콘트라스트 에디토리얼' },
      tagline: {
        en: 'Frame-first grooming, crisp contrast, magnetic first impression.',
        ko: '선명한 이목구비 프레임, 강한 대비감, 단번에 각인되는 첫인상.'
      },
      paletteName: { en: 'Obsidian · Chalk White · Terracotta', ko: '옵시디언 · 초크 화이트 · 테라코타' },
      palette: ['#111111', '#F8F6F2', '#A83D2D'],
      traits: {
        en: ['Hair & brow architecture', 'High-contrast tonal framing', 'Camera-ready lighting instincts'],
        ko: ['헤어·눈썹 프레임 정밀 설계', '명도 대비가 살아있는 스타일링', '사진·영상에서 즉시 시선을 끄는 인상']
      },
      levers: {
        en: [
          'Lock in brow geometry + clean hairline framing (highest ROI visual lever)',
          'Wear high-contrast near the face (deep ink, crisp ivory, muted crimson)',
          '10-minute upper-back wall angels daily so shoulders open naturally on camera'
        ],
        ko: [
          '눈썹 라인·헤어 볼륨 프레임 정비 (가장 즉각적인 비주얼 ROI 레버)',
          '얼굴 근처에 고대비 컬러(딥 잉크·아이보리·테라코타) 배치로 이목구비 강조',
          '매일 10분 월 엔젤 스트레칭으로 카메라 앞에서 자연스럽게 열리는 어깨선'
        ]
      },
      shift14: {
        en: 'Day 2: sharper facial framing · Day 7: wardrobe looks 2× more intentional · Day 14: unmistakable visual signature',
        ko: '2일차: 얼굴 프레임 정돈 · 7일차: 옷맵시 완성도 급상승 · 14일차: 확실한 나만의 비주얼 시그니처'
      },
      bestMatch: { en: 'Quiet Luxury Sculptor & Radiant Icon', ko: '콰이어트 럭셔리 스컬프터 & 래디언트 아이콘' }
    },
    {
      id: 'kinetic',
      code: 'GC-04',
      name: { en: 'Athletic Lean Kinetic', ko: '애슬레틱 린 키네틱' },
      tagline: {
        en: 'Lean muscle tone, high-protein fuel, unmistakable energy.',
        ko: '탄탄한 린 바디라인, 고단백 에너지 설계, 생동감 넘치는 아우라.'
      },
      paletteName: { en: 'Deep Slate · Stone Cream · Pine', ko: '딥 슬레이트 · 스톤 크림 · 파인 그린' },
      palette: ['#1B262C', '#EDE9E0', '#4F705B'],
      traits: {
        en: ['Protein-anchored body recomp', '8,500+ daily NEAT steps', 'Athletic shoulder-to-waist ratio'],
        ko: ['단백질 중심의 체성분 리컴프', '하루 8,500보+ 일상 활동량 자동화', '탄탄한 어깨·허리 비율 설계']
      },
      levers: {
        en: [
          'Hit protein target first every day (1.6–2.0g/kg) before discretionary carbs',
          '3× weekly progressive resistance (35 min) + 20-min post-meal walks',
          'Standardize 2 high-protein weekday lunches so diet fatigue drops to zero'
        ],
        ko: [
          '매일 체중 kg당 1.6~2.0g 단백질을 최우선 확보해 근손실 없는 라인 정리',
          '주 3회 35분 점진적 근력 운동 + 식후 20분 산책으로 혈당·체지방 동시 관리',
          '평일 고단백 점심 2종 고정으로 다이어트 의지력 소모 제로화'
        ]
      },
      shift14: {
        en: 'Day 5: afternoon energy dip vanishes · Day 10: waist de-bloat & muscle fullness · Day 14: visible athletic posture',
        ko: '5일차: 오후 피로감 급감 · 10일차: 허리선 정리·근육 탄력감 · 14일차: 확연히 달라진 애슬레틱 핏'
      },
      bestMatch: { en: 'De-Bloat Reset Strategist & Monochrome Architect', ko: '디블로트 리셋 전략가 & 모노크롬 아키텍트' }
    },
    {
      id: 'golden',
      code: 'GC-05',
      name: { en: 'Golden-Hour Muse', ko: '골든아워 뮤즈' },
      tagline: {
        en: 'Warm magnetic glow, relaxed symmetry, effortless charm.',
        ko: '따뜻하고 매력적인 윤기, 편안한 균형감, 힘 빼고 빛나는 무드.'
      },
      paletteName: { en: 'Warm Cocoa · Champagne · Amber Gold', ko: '웜 코코아 · 샴페인 · 앰버 골드' },
      palette: ['#3B281E', '#F6ECD9', '#C88A3B'],
      traits: {
        en: ['Warm undertone color harmony', 'Rested circadian vitality', 'Soft-sculpted hair & skin sheen'],
        ko: ['따뜻한 언더톤 컬러 하모니', '생체리듬 기반의 생기 있는 얼굴빛', '건강한 머릿결·피부 윤기 밸런스']
      },
      levers: {
        en: [
          '10-minute outdoor morning sunlight within 45 min of waking to anchor skin & sleep',
          'Swap harsh cool grays for champagne, camel, espresso, and warm gold accents',
          'Omega-3 + colorful polyphenol plate + nightly lip/cuticle/hair-end seal'
        ],
        ko: [
          '기상 후 45분 내 10분 야외 자연광 노출로 수면·피부 톤 리듬 고정',
          '차가운 회색 대신 샴페인·카멜·에스프레소·웜 골드 포인트로 혈색 살리기',
          '오메가3·항산화 컬러 식단 + 취침 전 입술·헤어 끝 보습 실링 루틴'
        ]
      },
      shift14: {
        en: 'Day 4: brighter under-eye tone · Day 9: softer hair & skin finish · Day 14: warm, magnetic presence',
        ko: '4일차: 눈 밑 칙칙함 완화 · 9일차: 머릿결·피부 윤기 개선 · 14일차: 따뜻하고 끌리는 분위기 완성'
      },
      bestMatch: { en: 'Glass-Skin Minimalist & Radiant Icon', ko: '글래스 스킨 미니멀리스트 & 래디언트 아이콘' }
    },
    {
      id: 'architect',
      code: 'GC-06',
      name: { en: 'Monochrome Architect', ko: '모노크롬 아키텍트' },
      tagline: {
        en: 'System-driven glow-up, zero guesswork, compounding polish.',
        ko: '시스템으로 만드는 글로우업, 흔들림 없는 루틴, 누적되는 세련됨.'
      },
      paletteName: { en: 'Graphite · Warm Mist · Steel', ko: '그래파이트 · 웜 미스트 · 스틸' },
      palette: ['#22252A', '#E6E4DF', '#6C7680'],
      traits: {
        en: ['Repeatable 20-min habit stack', 'Capsule wardrobe precision', 'Weekly metric-based polish'],
        ko: ['반복 가능한 20분 루틴 스택', '실패 없는 캡슐 워드로브 공식', '주간 체크인으로 누적되는 완성도']
      },
      levers: {
        en: [
          'Build a 7-piece core capsule (fit & fabric weight first, zero impulse buys)',
          'Anchor 3 non-negotiable habits on a 90-day grid (protein, steps, 10-min posture)',
          'Same-lighting biweekly photo check every other Sunday morning to track real change'
        ],
        ko: [
          '핏과 원단 중심의 7피스 핵심 캡슐 워드로브 구축 (충동구매 제거)',
          '90일 트래커에 절대 깨지지 않는 3대 루틴 고정 (단백질·걸음수·10분 자세교정)',
          '격주 일요일 아침 동일 조명 체크인 사진으로 객관적 변화 추적'
        ]
      },
      shift14: {
        en: 'Day 3: zero decision fatigue · Day 8: consistent sleep/meal cadence · Day 14: visibly sharper polish',
        ko: '3일차: 매일의 결정 피로 제거 · 8일차: 수면·식단 리듬 정착 · 14일차: 정돈된 고급감 완성'
      },
      bestMatch: { en: 'Quiet Luxury Sculptor & Athletic Lean Kinetic', ko: '콰이어트 럭셔리 스컬프터 & 애슬레틱 린 키네틱' }
    },
    {
      id: 'reset',
      code: 'GC-07',
      name: { en: 'De-Bloat Reset Strategist', ko: '디블로트 리셋 전략가' },
      tagline: {
        en: 'Fastest visible 14-day transformation through fluid & gut calm.',
        ko: '부기·소화 리듬을 잡아 14일 안에 가장 빠르게 티 나는 변화.'
      },
      paletteName: { en: 'Forest Ink · Oat Linen · Sage', ko: '포레스트 잉크 · 오트 리넨 · 세이지' },
      palette: ['#25302B', '#EFECE4', '#7B9A84'],
      traits: {
        en: ['Rapid facial & waist de-puff', 'Sodium-potassium precision', '3-hour pre-sleep kitchen close'],
        ko: ['얼굴·복부 부기 초단기 해소', '나트륨·칼륨 밸런스 정밀 조절', '취침 3시간 전 키친 클로즈']
      },
      levers: {
        en: [
          'Close the kitchen 3 hours before bed + 15-min evening walk to flatten morning bloat',
          'Start mornings with 500ml water + electrolytes before coffee; pair lunch with potassium-rich greens',
          '5-minute diaphragm breathing + neck drainage every night to release jaw tension'
        ],
        ko: [
          '취침 3시간 전 식사 마감 + 15분 저녁 산책으로 다음날 아침 부기 컷',
          '모닝 커피 전 물 500ml + 점심 칼륨 풍부한 채소·아보카도 조합 고정',
          '취침 전 5분 횡격막 호흡·목선 이완으로 턱 긴장 및 얼굴 붓기 완화'
        ]
      },
      shift14: {
        en: 'Day 2: lighter morning face · Day 6: flatter waist & cleaner digestion · Day 14: noticeably leaner look without crash dieting',
        ko: '2일차: 가벼워진 아침 얼굴 · 6일차: 복부 팽만 감소 · 14일차: 극단적 굶기 없이도 확연히 갸름해진 인상'
      },
      bestMatch: { en: 'Athletic Lean Kinetic & Glass-Skin Minimalist', ko: '애슬레틱 린 키네틱 & 글래스 스킨 미니멀리스트' }
    },
    {
      id: 'icon',
      code: 'GC-08',
      name: { en: 'Radiant High-Energy Icon', ko: '래디언트 아이콘' },
      tagline: {
        en: 'Full-stack 2027 reinvention: body, skin, style & aura aligned.',
        ko: '바디·피부·스타일·에너지가 하나로 맞물리는 2027 풀스택 글로우업.'
      },
      paletteName: { en: 'Plum Espresso · Silk Cream · Terracotta Rose', ko: '플럼 에스프레소 · 실크 크림 · 테라코타 로즈' },
      palette: ['#2A1F24', '#F5ECE6', '#B85A4B'],
      traits: {
        en: ['High-momentum 90-day sprint', 'Multi-lever visual upgrade', 'Magnetic room-entering energy'],
        ko: ['강력한 90일 윈터아크 추진력', '피부·체형·스타일 동시 업그레이드', '공간에 들어설 때 느껴지는 생기와 카리스마']
      },
      levers: {
        en: [
          'Stack the Big 3: 1.8g/kg protein + 30-min movement + strict 7.5h sleep anchor',
          'Upgrade your 3 signature visual signals: hair silhouette, clean shoes/bag, subtle scent',
          'Run the 14-Day Camera-Ready Reset first to lock in instant momentum before Month 2'
        ],
        ko: [
          '핵심 3대 축 동시 가동: 단백질 1.8g/kg + 30분 운동 + 7.5시간 수면 고정',
          '첫인상 3대 시그널 업그레이드: 헤어 실루엣, 깔끔한 슈즈·가방, 은은한 시그니처 향',
          '첫 14일 카메라-레디 리셋으로 눈에 보이는 변화를 먼저 만든 뒤 90일 루틴 확장'
        ]
      },
      shift14: {
        en: 'Day 4: visible energy & skin brightness · Day 10: clothes drape noticeably better · Day 14: friends ask what changed',
        ko: '4일차: 안색과 에너지 급상승 · 10일차: 확연히 달라진 옷 핏 · 14일차: 주변에서 먼저 달라졌다고 묻는 변화'
      },
      bestMatch: { en: 'High-Contrast Editorial & Golden-Hour Muse', ko: '하이 콘트라스트 에디토리얼 & 골든아워 뮤즈' }
    }
  ];

  const ARCHETYPE_MAP = ARCHETYPES.reduce(function (acc, item) {
    acc[item.id] = item;
    return acc;
  }, {});

  function clamp(num, min, max) {
    return Math.min(max, Math.max(min, num));
  }

  function sanitizeHandle(raw) {
    if (!raw || typeof raw !== 'string') return '';
    return raw.trim().replace(/[<>"]/g, '').slice(0, 26);
  }

  function selectArchetype(input) {
    const goal = input.goal || 'recomp';
    const vibe = input.vibe || 'quiet';
    const bottleneck = input.bottleneck || 'bloat';
    const contrast = input.contrast || 'medium';
    const timeBudget = String(input.timeBudget || '30');

    const scores = {
      sculptor: 0,
      glass: 0,
      editorial: 0,
      kinetic: 0,
      golden: 0,
      architect: 0,
      reset: 0,
      icon: 0
    };

    // Goal weights
    if (goal === 'debloat') { scores.reset += 4; scores.sculptor += 3; }
    else if (goal === 'skin') { scores.glass += 4; scores.golden += 2; }
    else if (goal === 'recomp') { scores.kinetic += 4; scores.icon += 2; }
    else if (goal === 'presence') { scores.editorial += 3; scores.icon += 3; scores.architect += 2; }

    // Vibe weights
    if (vibe === 'quiet') { scores.sculptor += 4; scores.architect += 2; }
    else if (vibe === 'editorial') { scores.editorial += 4; scores.icon += 2; }
    else if (vibe === 'warm') { scores.golden += 5; scores.glass += 1; }
    else if (vibe === 'athletic') { scores.kinetic += 4; scores.reset += 1; }

    // Bottleneck weights
    if (bottleneck === 'bloat') { scores.reset += 4; scores.sculptor += 2; }
    else if (bottleneck === 'skin') { scores.glass += 4; scores.golden += 2; }
    else if (bottleneck === 'posture') { scores.sculptor += 2; scores.architect += 3; scores.kinetic += 2; }
    else if (bottleneck === 'style') { scores.editorial += 4; scores.sculptor += 2; }
    else if (bottleneck === 'consistency') { scores.architect += 4; scores.icon += 2; }

    // Contrast weights
    if (contrast === 'high') { scores.editorial += 2; scores.sculptor += 1; }
    else if (contrast === 'soft') { scores.glass += 2; scores.golden += 2; }
    else { scores.architect += 1; scores.kinetic += 1; }

    // Time budget weights
    if (timeBudget === '60') { scores.icon += 3; scores.kinetic += 2; }
    else if (timeBudget === '15') { scores.reset += 2; scores.architect += 2; }
    else { scores.sculptor += 1; scores.glass += 1; }

    let bestId = 'sculptor';
    let bestScore = -1;
    Object.keys(scores).forEach(function (id) {
      if (scores[id] > bestScore) {
        bestScore = scores[id];
        bestId = id;
      }
    });

    return ARCHETYPE_MAP[bestId];
  }

  function calculatePrivateMetrics(input) {
    const heightCm = Number(input.heightCm);
    const weightKg = Number(input.weightKg);
    const age = Number(input.age);
    const sex = input.sex || 'unspecified';
    const activity = input.activity || 'moderate';
    const goal = input.goal || 'recomp';

    const hasBodyMetrics =
      Number.isFinite(heightCm) && heightCm >= 130 && heightCm <= 220 &&
      Number.isFinite(weightKg) && weightKg >= 35 && weightKg <= 180 &&
      Number.isFinite(age) && age >= 16 && age <= 80;

    const activityMult = {
      sedentary: 1.2,
      light: 1.375,
      moderate: 1.55,
      active: 1.725
    }[activity] || 1.55;

    if (!hasBodyMetrics) {
      return {
        personalized: false,
        caloriesTarget: goal === 'recomp' ? 1850 : 1950,
        proteinGrams: goal === 'recomp' ? 120 : 105,
        waterLiters: 2.4,
        stepsTarget: goal === 'debloat' ? 8500 : 9000,
        sodiumCapMg: goal === 'debloat' ? 1800 : 2100
      };
    }

    // Mifflin-St Jeor equation (private, client-only)
    const sexOffset = sex === 'male' ? 5 : (sex === 'female' ? -161 : -78);
    const bmr = 10 * weightKg + 6.25 * heightCm - 5 * age + sexOffset;
    const tdee = Math.round(bmr * activityMult);

    let calorieDelta = -220;
    if (goal === 'recomp') calorieDelta = -280;
    else if (goal === 'debloat') calorieDelta = -200;
    else if (goal === 'skin') calorieDelta = -100;
    else if (goal === 'presence') calorieDelta = -180;

    const minSafeCalories = sex === 'male' ? 1500 : 1250;
    const caloriesTarget = Math.max(minSafeCalories, Math.round((tdee + calorieDelta) / 10) * 10);
    const proteinMultiplier = goal === 'recomp' ? 1.8 : 1.6;
    const proteinGrams = clamp(Math.round(weightKg * proteinMultiplier), 75, 210);
    const waterLiters = Number(clamp(weightKg * 0.036, 2.0, 3.8).toFixed(1));
    const stepsTarget = goal === 'recomp' ? 9500 : 8500;
    const sodiumCapMg = goal === 'debloat' ? 1800 : 2100;

    return {
      personalized: true,
      tdee: tdee,
      caloriesTarget: caloriesTarget,
      proteinGrams: proteinGrams,
      waterLiters: waterLiters,
      stepsTarget: stepsTarget,
      sodiumCapMg: sodiumCapMg
    };
  }

  function diagnose(rawInput) {
    const input = rawInput || {};
    const archetype = selectArchetype(input);
    const timeBudget = String(input.timeBudget || '30');
    const wakeHabit = input.wakeHabit || 'mid';
    const goal = input.goal || 'recomp';
    const bottleneck = input.bottleneck || 'bloat';

    let readiness = 79;
    if (timeBudget === '60') readiness += 9;
    else if (timeBudget === '30') readiness += 5;
    else readiness += 2;

    if (wakeHabit === 'early') readiness += 6;
    else if (wakeHabit === 'mid') readiness += 3;
    else readiness += 0;

    if (goal === 'debloat' && bottleneck === 'bloat') readiness += 3;
    if (goal === 'skin' && bottleneck === 'skin') readiness += 3;
    if (goal === 'recomp' && bottleneck === 'consistency') readiness += 2;

    readiness = clamp(readiness, 74, 97);

    const visibleWindowDays = bottleneck === 'bloat' || bottleneck === 'style' ? 10 : 14;
    const privatePlan = calculatePrivateMetrics(input);

    return {
      archetype: archetype,
      readinessScore: readiness,
      visibleWindowDays: visibleWindowDays,
      handle: sanitizeHandle(input.handle),
      privatePlan: privatePlan
    };
  }

  // Strictly privacy-safe share payload: NEVER includes weight, height, age, sex, or calories.
  function buildSharePayload(result, lang) {
    return {
      a: result.archetype.id,
      s: result.readinessScore,
      d: result.visibleWindowDays,
      h: sanitizeHandle(result.handle),
      l: lang === 'ko' ? 'ko' : 'en'
    };
  }

  function encodeShareParams(result, lang) {
    const payload = buildSharePayload(result, lang);
    const params = new URLSearchParams();
    params.set('a', payload.a);
    params.set('s', String(payload.s));
    params.set('d', String(payload.d));
    if (payload.h) params.set('h', payload.h);
    params.set('l', payload.l);
    return params.toString();
  }

  function decodeShareParams(queryString) {
    const params = new URLSearchParams(queryString || '');
    const id = params.get('a');
    if (!id || !ARCHETYPE_MAP[id]) return null;
    const score = clamp(Number(params.get('s')) || 86, 70, 99);
    const days = clamp(Number(params.get('d')) || 14, 7, 30);
    const handle = sanitizeHandle(params.get('h') || '');
    const lang = params.get('l') === 'ko' ? 'ko' : 'en';
    return {
      archetype: ARCHETYPE_MAP[id],
      readinessScore: score,
      visibleWindowDays: days,
      handle: handle,
      lang: lang,
      privatePlan: calculatePrivateMetrics({ goal: 'recomp' })
    };
  }

  return {
    ARCHETYPES: ARCHETYPES,
    ARCHETYPE_MAP: ARCHETYPE_MAP,
    diagnose: diagnose,
    calculatePrivateMetrics: calculatePrivateMetrics,
    buildSharePayload: buildSharePayload,
    encodeShareParams: encodeShareParams,
    decodeShareParams: decodeShareParams
  };
}));
