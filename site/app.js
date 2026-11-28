(function () {
  'use strict';

  const Engine = window.GlowCodeEngine;
  const Config = window.GLOWCODE_CONFIG || {
    gumroadUrl: 'https://playmaster72.gumroad.com/l/glowcode-2027?offer_code=CYBER40',
    companions: []
  };

  const I18N = {
    en: {
      promoPill: 'CYBER40 · 40% OFF KIT',
      sharedCta: 'Decode Your Own GlowCode →',
      eyebrow: '2027 VISUAL AURA & BODY RECOMP DIAGNOSTIC',
      heroTitle: 'Your 2027 Glow-Up,<br>Decoded Like an Editorial.',
      heroSub: 'Skip generic advice. In 60 seconds, uncover your 1-of-8 GlowCode Archetype, signature contrast palette, highest-ROI de-bloat & physique levers, and a privacy-safe 9:16 story card built to share.',
      meta1: '100% Client-Side & Private',
      meta2: '9:16 Story + 16:9 X Card Export',
      meta3: 'Zero Weight Exposed on Cards',
      sampleTitle: 'Quiet Luxury Sculptor',
      sampleCopy: 'Every card pairs your visual archetype with a 3-tone wardrobe/lighting palette, readiness index, and 14-day visible shift timeline.',
      formTitle: '60-Second Diagnostic',
      formStep: '6 SIGNALS · LIVE',
      qGoal: '1. Primary 2027 Visual Upgrade',
      goalRecomp: 'Lean Body Recomp<small>Tighter waist, athletic tone</small>',
      goalDebloat: 'Jawline & De-Bloat<small>Crisp morning facial contours</small>',
      goalSkin: 'Glass-Skin Glow<small>Calm barrier, brighter tone</small>',
      goalPresence: 'Camera & Aura Presence<small>Posture, contrast & style</small>',
      qVibe: '2. Target Aesthetic Energy',
      vibeQuiet: 'Quiet Luxury<small>Minimal, sharp, understated</small>',
      vibeEditorial: 'High-Contrast Editorial<small>Bold framing, monochrome chic</small>',
      vibeWarm: 'Golden-Hour Warmth<small>Soft sheen, approachable glow</small>',
      vibeAthletic: 'Athletic Kinetic<small>Lean, energized, crisp fit</small>',
      qBottleneck: '3. Biggest Visual Bottleneck Right Now',
      bnBloat: 'Morning Puffiness<small>Face/waist water retention</small>',
      bnSkin: 'Dull / Uneven Skin<small>Texture, fatigue, redness</small>',
      bnPosture: 'Tech-Neck & Posture<small>Rounded shoulders on camera</small>',
      bnStyle: 'Flat Color / Hair Frame<small>Clothes don\'t sharpen features</small>',
      bnConsistency: 'Routine Drop-Off<small>Start strong, quit Week 2</small>',
      qContrast: '4. Natural Feature Contrast (Hair vs. Skin)',
      contrastHigh: 'High Contrast',
      contrastMed: 'Medium',
      contrastSoft: 'Soft / Muted',
      qTime: '5. Realistic Daily Glow-Up Budget',
      time15: '15 min / day',
      time30: '30 min / day',
      time60: '60 min / day',
      qWake: '6. Current Sleep & Wake Rhythm',
      wakeEarly: 'Before 7:30 AM',
      wakeMid: '7:30–9:30 AM',
      wakeLate: 'Night Owl',
      qHandle: 'Card Name or @Handle (Optional)',
      privateTitle: 'Optional Precision Macro & Hydration Calibration',
      privacyBadge: 'NEVER ON SHARE CARD',
      sexNeutral: 'Neutral',
      sexFemale: 'Female',
      sexMale: 'Male',
      decodeBtn: 'Decode My 2027 GlowCode',
      lblReadiness: 'Glow Readiness',
      lblWindow: 'First Visible Shift',
      lblLevers: 'Top 3 High-ROI Glow Levers',
      lblShift: '14-DAY VISIBLE TRAJECTORY',
      lblPrivateTargets: 'Private Daily Calibration (Local Only)',
      btnStory: '9:16 Story PNG',
      btnWide: '16:9 X Card PNG',
      btnCopy: 'Copy Share Link',
      btnShareX: 'Share on X ↗',
      btnShareThreads: 'Share on Threads ↗',
      exportNote: 'Privacy guarantee: PNG cards and share links never include weight, age, or calories.',
      upsellEyebrow: 'COMPLETE 90-DAY WINTER ARC SYSTEM',
      upsellTitle: 'Turn Your GlowCode Into a 90-Day Physical Transformation.',
      upsellSub: 'Get the full printable dossier, formula-driven Excel/Google Sheets recomp tracker, 56-item high-protein & de-bloat Notion library, and 14-Day Camera-Ready Reset sheet.',
      b1: '18-Page Editorial Playbook PDF (all 8 archetypes, jawline/posture & wardrobe contrast maps)',
      b2: '5-Tab Auto-Formula Excel / Google Sheets Command Tracker (Mifflin-St Jeor + 90-day streak grid)',
      b3: '56 EN/KO High-Protein Glow Meals, De-Bloat Drinks & 10-Min Habit Library (Notion/CSV)',
      b4: '1-Page Printable 14-Day Camera-Ready Mirror Checklist PDF (instant digital download)',
      priceCode: 'AUTO-APPLIED CODE: CYBER40 (40% OFF)',
      buyCta: 'Get GlowCode 2027 Kit →',
      buyFootnote: 'Instant ZIP download · Works in Excel, Google Sheets & Notion · One-time purchase',
      compTitle: 'Live 2027 Companion Kits (40% Off With CYBER40)',
      footerNote: 'Wellness & aesthetic planning tool for educational purposes; not medical advice.',
      copied: 'Share link copied! Send it to a friend or drop it in your bio.',
      downloaded: 'High-DPI editorial card downloaded.'
    },
    ko: {
      promoPill: 'CYBER40 · 키트 40% 할인',
      sharedCta: '내 글로우코드도 진단하기 →',
      eyebrow: '2027 비주얼 아우라 & 바디 리컴프 진단',
      heroTitle: '2027 글로우업 코드,<br>화보 리포트처럼 진단하세요.',
      heroSub: '뻔한 조언은 버리세요. 60초 만에 8가지 에디토리얼 글로우 아키타입, 퍼스널 대비 컬러 팔레트, 가장 빨리 티 나는 부기·체형 레버, 그리고 프라이버시 안전 9:16 스토리 카드를 받아보세요.',
      meta1: '100% 브라우저 로컬 계산',
      meta2: '9:16 인스타 스토리 + 16:9 X 카드 저장',
      meta3: '카드에 체중·나이 절대 미노출',
      sampleTitle: '콰이어트 럭셔리 스컬프터',
      sampleCopy: '진단 카드에는 아키타입, 3색 워드로브·조명 팔레트, 준비도 지수, 14일 체감 변화 로드맵이 담깁니다.',
      formTitle: '60초 비주얼 진단',
      formStep: '6개 시그널 · 실시간',
      qGoal: '1. 2027년 가장 바꾸고 싶은 핵심 포인트',
      goalRecomp: '린 바디 리컴프<small>탄탄한 허리선·체지방 정리</small>',
      goalDebloat: '턱선·부기 리셋<small>아침 얼굴 윤곽 선명하게</small>',
      goalSkin: '글래스 스킨 광채<small>피부 장벽·맑은 톤 회복</small>',
      goalPresence: '카메라·분위기 아우라<small>자세·명도 대비·스타일 완성</small>',
      qVibe: '2. 지향하는 비주얼 무드',
      vibeQuiet: '콰이어트 럭셔리<small>미니멀·고급·절제된 선</small>',
      vibeEditorial: '하이 콘트라스트<small>또렷한 프레임·시크 모노크롬</small>',
      vibeWarm: '골든아워 웜 글로우<small>따뜻한 윤기·호감형 생기</small>',
      vibeAthletic: '애슬레틱 키네틱<small>탄력·건강·깔끔한 핏</small>',
      qBottleneck: '3. 지금 가장 아쉬운 비주얼 병목',
      bnBloat: '아침 얼굴·몸 부기<small>전날 나트륨·수분 정체</small>',
      bnSkin: '칙칙함·피부결<small>붉은기·피로 누적</small>',
      bnPosture: '거북목·말린 어깨<small>사진에서 목선이 짧아 보임</small>',
      bnStyle: '애매한 컬러·헤어<small>이목구비가 살아나지 않음</small>',
      bnConsistency: '루틴 2주차 이탈<small>작심삼일 반복</small>',
      qContrast: '4. 본연의 이목구비 대비감 (헤어 vs 피부)',
      contrastHigh: '고대비 (선명)',
      contrastMed: '중간 대비',
      contrastSoft: '소프트 · 뮤트',
      qTime: '5. 현실적인 하루 투자 시간',
      time15: '하루 15분',
      time30: '하루 30분',
      time60: '하루 60분',
      qWake: '6. 현재 수면·기상 리듬',
      wakeEarly: '오전 7:30 이전',
      wakeMid: '오전 7:30~9:30',
      wakeLate: '올빼미형',
      qHandle: '카드에 넣을 닉네임 또는 @아이디 (선택)',
      privateTitle: '선택 입력: 정밀 단백질·수분·칼로리 계산 (로컬 전용)',
      privacyBadge: '공유 카드 절대 비공개',
      sexNeutral: '중립 기준',
      sexFemale: '여성',
      sexMale: '남성',
      decodeBtn: '내 2027 글로우코드 진단하기',
      lblReadiness: '글로우 준비도',
      lblWindow: '첫 체감 변화',
      lblLevers: '가장 빨리 티 나는 핵심 레버 Top 3',
      lblShift: '14일 체감 변화 타임라인',
      lblPrivateTargets: '나만의 데일리 기준치 (외부 전송 없음)',
      btnStory: '9:16 스토리 PNG',
      btnWide: '16:9 X 카드 PNG',
      btnCopy: '공유 링크 복사',
      btnShareX: 'X에 결과 공유 ↗',
      btnShareThreads: 'Threads에 공유 ↗',
      exportNote: '프라이버시 보장: 저장되는 PNG 카드와 공유 링크에는 체중·나이·칼로리가 절대 포함되지 않습니다.',
      upsellEyebrow: '90일 윈터아크 풀 패키지',
      upsellTitle: '진단 결과를 90일 실제 외모·체형 변화로 완성하세요.',
      upsellSub: '18페이지 에디토리얼 플레이북 PDF, 자동 수식 엑셀/구글 시트 트래커, 한/영 56종 고단백·디블로트 노션 라이브러리, 14일 거울 앞 리셋 체크리스트까지 한 번에.',
      b1: '18페이지 에디토리얼 플레이북 PDF (8종 아키타입별 턱선·자세·컬러 스타일링 가이드)',
      b2: '5개 탭 자동 수식 엑셀/구글 시트 트래커 (기초대사·단백질 자동 계산 + 90일 스트릭)',
      b3: '56종 한/영 고단백 글로우 식단·디블로트 음료·10분 습관 라이브러리 (Notion/CSV)',
      b4: '1페이지 출력용 14일 카메라-레디 리셋 체크리스트 PDF (즉시 다운로드)',
      priceCode: '코드 자동 적용: CYBER40 (40% 즉시 할인)',
      buyCta: 'GlowCode 2027 풀 키트 받기 →',
      buyFootnote: '결제 즉시 ZIP 다운로드 · 엑셀/구글시트/노션 호환 · 1회 결제 평생 소장',
      compTitle: '지금 바로 구매 가능한 2027 컴패니언 키트 (CYBER40 40% 할인)',
      footerNote: '본 도구는 셀프케어·라이프스타일 계획용 정보 제공 도구이며 의학적 진단을 대체하지 않습니다.',
      copied: '공유 링크가 복사되었습니다! 인스타 바이오나 친구에게 바로 보내보세요.',
      downloaded: '고해상도 에디토리얼 PNG 카드가 저장되었습니다.'
    }
  };

  const state = {
    lang: 'en',
    goal: 'recomp',
    vibe: 'quiet',
    bottleneck: 'bloat',
    contrast: 'medium',
    timeBudget: '30',
    wakeHabit: 'mid',
    handle: '',
    heightCm: '',
    weightKg: '',
    age: '',
    sex: 'unspecified'
  };

  let currentResult = null;

  function applyI18n() {
    const dict = I18N[state.lang];
    document.documentElement.lang = state.lang;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      const key = el.getAttribute('data-i18n');
      if (dict[key]) el.innerHTML = dict[key];
    });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
      const key = el.getAttribute('data-i18n-html');
      if (dict[key]) el.innerHTML = dict[key];
    });
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.classList.toggle('active', btn.getAttribute('data-lang') === state.lang);
    });
    renderCompanions();
  }

  function renderCompanions() {
    const grid = document.getElementById('companionGrid');
    if (!grid || !Array.isArray(Config.companions)) return;
    grid.innerHTML = Config.companions.map(function (c) {
      const title = state.lang === 'ko' ? c.titleKo : c.titleEn;
      const desc = state.lang === 'ko' ? c.descKo : c.descEn;
      const cta = state.lang === 'ko' ? '즉시 다운로드 →' : 'Instant Download →';
      return (
        '<a class="companion-card" href="' + c.url + '" target="_blank" rel="noopener" data-umami-event="gumroad-click">' +
          '<div>' +
            '<div class="companion-tag">' + c.tag + ' · ' + c.price + '</div>' +
            '<h4>' + title + '</h4>' +
            '<p>' + desc + '</p>' +
          '</div>' +
          '<div class="companion-cta">' + cta + '</div>' +
        '</a>'
      );
    }).join('');
  }

  function renderResult(result) {
    currentResult = result;
    const arch = result.archetype;
    const lang = state.lang;

    document.getElementById('resCode').textContent = 'DOSSIER · ' + arch.code;
    document.getElementById('resHandle').textContent = result.handle ? result.handle : 'WINTER ARC 2027';
    document.getElementById('resName').textContent = arch.name[lang];
    document.getElementById('resTagline').textContent = arch.tagline[lang];
    document.getElementById('resScore').textContent = result.readinessScore + ' / 100';
    document.getElementById('resWindow').textContent = (lang === 'ko' ? result.visibleWindowDays + '일 차' : 'Day ' + result.visibleWindowDays);
    document.getElementById('resPaletteLabel').textContent =
      (lang === 'ko' ? '시그니처 컬러 하모니 · ' : 'Signature Palette · ') + arch.paletteName[lang];

    document.getElementById('resPalette').innerHTML = arch.palette.map(function (hex) {
      return (
        '<div class="swatch-item">' +
          '<div class="swatch-color" style="background:' + hex + '"></div>' +
          '<div class="swatch-hex">' + hex + '</div>' +
        '</div>'
      );
    }).join('');

    document.getElementById('resLevers').innerHTML = arch.levers[lang].map(function (item) {
      return '<li>' + item + '</li>';
    }).join('');

    document.getElementById('resShift').textContent = arch.shift14[lang];

    const p = result.privatePlan;
    const labels = lang === 'ko'
      ? { cal: '목표 칼로리', pro: '단백질', water: '수분', steps: '걸음수' }
      : { cal: 'Target kcal', pro: 'Protein', water: 'Hydration', steps: 'Daily Steps' };

    document.getElementById('resPrivateTargets').innerHTML =
      '<div class="target-chip"><span>' + labels.cal + '</span><strong>' + p.caloriesTarget + '</strong></div>' +
      '<div class="target-chip"><span>' + labels.pro + '</span><strong>' + p.proteinGrams + 'g</strong></div>' +
      '<div class="target-chip"><span>' + labels.water + '</span><strong>' + p.waterLiters + 'L</strong></div>' +
      '<div class="target-chip"><span>' + labels.steps + '</span><strong>' + p.stepsTarget.toLocaleString() + '</strong></div>';
  }

  function runDiagnosis() {
    const result = Engine.diagnose(state);
    renderResult(result);
  }

  function wrapText(ctx, text, x, y, maxWidth, lineHeight, maxLines) {
    const words = text.split(/\s+/);
    let line = '';
    let lines = [];
    for (let i = 0; i < words.length; i++) {
      const test = line ? line + ' ' + words[i] : words[i];
      if (ctx.measureText(test).width > maxWidth && line) {
        lines.push(line);
        line = words[i];
      } else {
        line = test;
      }
    }
    if (line) lines.push(line);
    if (maxLines && lines.length > maxLines) {
      lines = lines.slice(0, maxLines);
      lines[maxLines - 1] = lines[maxLines - 1].replace(/\s+\S*$/, '') + '…';
    }
    lines.forEach(function (l, idx) {
      ctx.fillText(l, x, y + idx * lineHeight);
    });
    return y + lines.length * lineHeight;
  }

  function exportCardPng(aspect) {
    if (!currentResult) return;
    const arch = currentResult.archetype;
    const lang = state.lang;
    const isStory = aspect === 'story';
    const W = isStory ? 1080 : 1600;
    const H = isStory ? 1920 : 900;

    const canvas = document.createElement('canvas');
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext('2d');

    // Warm editorial paper base
    ctx.fillStyle = '#F6F1E9';
    ctx.fillRect(0, 0, W, H);

    // Subtle tonal wash using archetype accent
    const grad = ctx.createRadialGradient(W * 0.85, H * 0.14, 40, W * 0.85, H * 0.14, W * 0.68);
    grad.addColorStop(0, arch.palette[2] + '33');
    grad.addColorStop(1, 'rgba(246,241,233,0)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    // Double editorial frame
    const pad = isStory ? 64 : 48;
    ctx.strokeStyle = '#171512';
    ctx.lineWidth = 3;
    ctx.strokeRect(pad, pad, W - pad * 2, H - pad * 2);
    ctx.strokeStyle = '#D6CCBC';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(pad + 14, pad + 14, W - (pad + 14) * 2, H - (pad + 14) * 2);

    const innerX = pad + 56;
    const innerW = W - (pad + 56) * 2;

    // Header row
    ctx.fillStyle = '#5C5449';
    ctx.font = '600 ' + (isStory ? 24 : 20) + 'px "JetBrains Mono", monospace';
    ctx.fillText('GLOWCODE 2027 · ' + arch.code, innerX, pad + (isStory ? 88 : 74));

    const handleText = currentResult.handle || 'WINTER ARC EDITION';
    const hw = ctx.measureText(handleText).width;
    ctx.fillText(handleText, W - innerX - hw, pad + (isStory ? 88 : 74));

    ctx.strokeStyle = '#D6CCBC';
    ctx.beginPath();
    ctx.moveTo(innerX, pad + (isStory ? 114 : 96));
    ctx.lineTo(W - innerX, pad + (isStory ? 114 : 96));
    ctx.stroke();

    if (isStory) {
      // 9:16 Story Editorial Layout
      ctx.fillStyle = '#A8452B';
      ctx.font = '600 24px "JetBrains Mono", monospace';
      ctx.fillText(lang === 'ko' ? '2027 비주얼 아우라 아키타입' : '2027 VISUAL AURA ARCHETYPE', innerX, 260);

      ctx.fillStyle = '#171512';
      ctx.font = '700 84px Georgia, "Cormorant Garamond", serif';
      const afterTitleY = wrapText(ctx, arch.name[lang], innerX, 360, innerW, 96, 2);

      ctx.fillStyle = '#5C5449';
      ctx.font = '400 34px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
      wrapText(ctx, arch.tagline[lang], innerX, afterTitleY + 26, innerW, 48, 3);

      // Score + Shift cards
      const boxY = 670;
      const halfW = (innerW - 28) / 2;
      ctx.fillStyle = '#FDFAF5';
      ctx.fillRect(innerX, boxY, halfW, 180);
      ctx.fillRect(innerX + halfW + 28, boxY, halfW, 180);
      ctx.strokeStyle = '#D6CCBC';
      ctx.strokeRect(innerX, boxY, halfW, 180);
      ctx.strokeRect(innerX + halfW + 28, boxY, halfW, 180);

      ctx.fillStyle = '#877D6F';
      ctx.font = '600 22px "JetBrains Mono", monospace';
      ctx.fillText(lang === 'ko' ? 'GLOW READINESS' : 'GLOW READINESS', innerX + 28, boxY + 48);
      ctx.fillText(lang === 'ko' ? 'FIRST VISIBLE SHIFT' : 'FIRST VISIBLE SHIFT', innerX + halfW + 56, boxY + 48);

      ctx.fillStyle = '#171512';
      ctx.font = '700 72px Georgia, serif';
      ctx.fillText(currentResult.readinessScore + '/100', innerX + 28, boxY + 132);
      ctx.fillText((lang === 'ko' ? currentResult.visibleWindowDays + '일' : 'Day ' + currentResult.visibleWindowDays), innerX + halfW + 56, boxY + 132);

      // Color harmony swatches
      const palY = 910;
      ctx.fillStyle = '#5C5449';
      ctx.font = '600 22px "JetBrains Mono", monospace';
      ctx.fillText((lang === 'ko' ? 'SIGNATURE PALETTE · ' : 'SIGNATURE PALETTE · ') + arch.paletteName[lang].toUpperCase(), innerX, palY);

      const swW = (innerW - 36) / 3;
      arch.palette.forEach(function (hex, i) {
        const sx = innerX + i * (swW + 18);
        ctx.fillStyle = hex;
        ctx.fillRect(sx, palY + 26, swW, 110);
        ctx.strokeStyle = '#17151222';
        ctx.strokeRect(sx, palY + 26, swW, 110);
        ctx.fillStyle = '#5C5449';
        ctx.font = '600 22px "JetBrains Mono", monospace';
        ctx.fillText(hex, sx + 12, palY + 168);
      });

      // Top 3 Levers
      const levY = 1155;
      ctx.fillStyle = '#A8452B';
      ctx.font = '600 22px "JetBrains Mono", monospace';
      ctx.fillText(lang === 'ko' ? 'TOP 3 HIGH-ROI GLOW LEVERS' : 'TOP 3 HIGH-ROI GLOW LEVERS', innerX, levY);

      let cy = levY + 48;
      arch.levers[lang].forEach(function (lev, idx) {
        ctx.fillStyle = '#171512';
        ctx.font = '600 28px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
        cy = wrapText(ctx, '0' + (idx + 1) + '  ' + lev, innerX, cy, innerW, 40, 2) + 26;
      });

      // Dark editorial footer bar
      ctx.fillStyle = '#171512';
      ctx.fillRect(innerX, 1590, innerW, 140);
      ctx.fillStyle = '#DFBA7C';
      ctx.font = '600 20px "JetBrains Mono", monospace';
      ctx.fillText('14-DAY TRAJECTORY', innerX + 32, 1636);
      ctx.fillStyle = '#F6F1E9';
      ctx.font = '400 25px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
      wrapText(ctx, arch.shift14[lang], innerX + 32, 1676, innerW - 64, 34, 2);

      // Watermark URL
      ctx.fillStyle = '#877D6F';
      ctx.font = '600 22px "JetBrains Mono", monospace';
      ctx.fillText('quietstack-labs.github.io/glowcode-2027', innerX, H - pad - 40);
    } else {
      // 16:9 X / Threads Card Layout
      const leftW = 860;
      ctx.fillStyle = '#A8452B';
      ctx.font = '600 20px "JetBrains Mono", monospace';
      ctx.fillText('2027 VISUAL AURA ARCHETYPE', innerX, 206);

      ctx.fillStyle = '#171512';
      ctx.font = '700 68px Georgia, "Cormorant Garamond", serif';
      const afterY = wrapText(ctx, arch.name[lang], innerX, 286, leftW, 78, 2);

      ctx.fillStyle = '#5C5449';
      ctx.font = '400 26px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
      wrapText(ctx, arch.tagline[lang], innerX, afterY + 18, leftW, 38, 2);

      // Levers on bottom-left
      let ly = 515;
      ctx.fillStyle = '#A8452B';
      ctx.font = '600 18px "JetBrains Mono", monospace';
      ctx.fillText('TOP 3 HIGH-ROI GLOW LEVERS', innerX, ly);
      ly += 38;
      arch.levers[lang].forEach(function (lev, idx) {
        ctx.fillStyle = '#171512';
        ctx.font = '500 22px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
        ly = wrapText(ctx, '0' + (idx + 1) + '  ' + lev, innerX, ly, leftW, 32, 2) + 14;
      });

      // Right dossier column
      const rightX = innerX + leftW + 44;
      const rightW = W - innerX - rightX;
      ctx.fillStyle = '#171512';
      ctx.fillRect(rightX, 186, rightW, 560);

      ctx.fillStyle = '#DFBA7C';
      ctx.font = '600 18px "JetBrains Mono", monospace';
      ctx.fillText('GLOW READINESS', rightX + 32, 240);
      ctx.fillStyle = '#F6F1E9';
      ctx.font = '700 84px Georgia, serif';
      ctx.fillText(currentResult.readinessScore + '/100', rightX + 32, 330);

      ctx.fillStyle = '#DFBA7C';
      ctx.font = '600 18px "JetBrains Mono", monospace';
      ctx.fillText('VISIBLE SHIFT: DAY ' + currentResult.visibleWindowDays, rightX + 32, 386);

      // Swatches inside right column
      const swSize = (rightW - 64 - 24) / 3;
      arch.palette.forEach(function (hex, i) {
        const sx = rightX + 32 + i * (swSize + 12);
        ctx.fillStyle = hex;
        ctx.fillRect(sx, 424, swSize, 86);
        ctx.strokeStyle = 'rgba(255,255,255,0.28)';
        ctx.strokeRect(sx, 424, swSize, 86);
        ctx.fillStyle = '#CFC6B9';
        ctx.font = '500 16px "JetBrains Mono", monospace';
        ctx.fillText(hex, sx + 6, 536);
      });

      ctx.fillStyle = '#CFC6B9';
      ctx.font = '400 20px "Plus Jakarta Sans", "Noto Sans KR", sans-serif';
      wrapText(ctx, arch.shift14[lang], rightX + 32, 586, rightW - 64, 30, 4);

      ctx.fillStyle = '#877D6F';
      ctx.font = '600 18px "JetBrains Mono", monospace';
      ctx.fillText('quietstack-labs.github.io/glowcode-2027', innerX, H - pad - 30);
    }

    const link = document.createElement('a');
    link.download = 'glowcode-2027-' + arch.id + '-' + aspect + '.png';
    link.href = canvas.toDataURL('image/png');
    link.click();

    document.getElementById('exportStatus').textContent = I18N[state.lang].downloaded;
  }

  function wireControls() {
    document.querySelectorAll('.pill-grid').forEach(function (group) {
      const field = group.getAttribute('data-field');
      group.querySelectorAll('.choice-pill').forEach(function (btn) {
        btn.addEventListener('click', function () {
          group.querySelectorAll('.choice-pill').forEach(function (b) { b.classList.remove('active'); });
          btn.classList.add('active');
          state[field] = btn.getAttribute('data-value');
          runDiagnosis();
        });
      });
    });

    ['handleInput', 'heightInput', 'weightInput', 'ageInput', 'sexInput'].forEach(function (id) {
      const el = document.getElementById(id);
      if (!el) return;
      el.addEventListener('input', function () {
        const key = id.replace('Input', '');
        state[key === 'height' ? 'heightCm' : key === 'weight' ? 'weightKg' : key] = el.value;
        runDiagnosis();
      });
    });

    document.getElementById('glowForm').addEventListener('submit', function (e) {
      e.preventDefault();
      runDiagnosis();
      document.getElementById('resultCard').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });

    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.lang = btn.getAttribute('data-lang');
        applyI18n();
        if (currentResult) renderResult(currentResult);
      });
    });

    document.getElementById('btnStory').addEventListener('click', function () { exportCardPng('story'); });
    document.getElementById('btnWide').addEventListener('click', function () { exportCardPng('wide'); });

    document.getElementById('btnCopyLink').addEventListener('click', function () {
      if (!currentResult) return;
      const qs = Engine.encodeShareParams(currentResult, state.lang);
      const url = window.location.origin + window.location.pathname + '?' + qs;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).catch(function () {});
      }
      window.history.replaceState(null, '', '?' + qs);
      document.getElementById('exportStatus').textContent = I18N[state.lang].copied;
    });

    const shareXBtn = document.getElementById('btnShareX');
    if (shareXBtn) {
      shareXBtn.addEventListener('click', function () {
        if (!currentResult) return;
        const qs = Engine.encodeShareParams(currentResult, state.lang);
        const url = window.location.origin + window.location.pathname + '?' + qs;
        const arch = (currentResult.archetype && (currentResult.archetype.name?.[state.lang] || currentResult.archetype.name?.en || currentResult.archetype.title?.[state.lang] || currentResult.archetype.title?.en)) || '2027 GlowCode';
        const text = state.lang === 'ko'
          ? `내 2027 글로우코드 아우라: "${arch}" — 60초 무료 비주얼 리셋 진단`
          : `My 2027 GlowCode visual aura is "${arch}" — decode your 90-day Winter Arc blueprint`;
        window.open('https://twitter.com/intent/tweet?text=' + encodeURIComponent(text) + '&url=' + encodeURIComponent(url), '_blank', 'noopener,noreferrer');
      });
    }

    const shareThreadsBtn = document.getElementById('btnShareThreads');
    if (shareThreadsBtn) {
      shareThreadsBtn.addEventListener('click', function () {
        if (!currentResult) return;
        const qs = Engine.encodeShareParams(currentResult, state.lang);
        const url = window.location.origin + window.location.pathname + '?' + qs;
        const arch = (currentResult.archetype && (currentResult.archetype.name?.[state.lang] || currentResult.archetype.name?.en || currentResult.archetype.title?.[state.lang] || currentResult.archetype.title?.en)) || '2027 GlowCode';
        const text = state.lang === 'ko'
          ? `내 2027 글로우코드 아우라: "${arch}" — 60초 무료 비주얼 리셋 진단 ${url}`
          : `My 2027 GlowCode visual aura is "${arch}" — decode your 90-day Winter Arc blueprint ${url}`;
        window.open('https://www.threads.net/intent/post?text=' + encodeURIComponent(text), '_blank', 'noopener,noreferrer');
      });
    }

    const buyBtn = document.getElementById('primaryBuyBtn');
    if (buyBtn && Config.gumroadUrl) {
      buyBtn.href = Config.gumroadUrl;
    }
  }

  function init() {
    wireControls();
    const shared = Engine.decodeShareParams(window.location.search);
    if (shared) {
      state.lang = shared.lang;
      applyI18n();
      renderResult(shared);
      const banner = document.getElementById('sharedBanner');
      const text = document.getElementById('sharedBannerText');
      banner.classList.remove('hidden');
      const who = shared.handle || (state.lang === 'ko' ? '친구' : 'Your friend');
      text.textContent = state.lang === 'ko'
        ? who + '님의 2027 글로우코드: 「' + shared.archetype.name.ko + '」 (준비도 ' + shared.readinessScore + '/100)'
        : who + '\'s 2027 GlowCode: "' + shared.archetype.name.en + '" (Readiness ' + shared.readinessScore + '/100)';
    } else {
      if ((navigator.language || '').toLowerCase().startsWith('ko')) {
        state.lang = 'ko';
      }
      applyI18n();
      runDiagnosis();
    }
  }

  document.addEventListener('DOMContentLoaded', init);
})();
