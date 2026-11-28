"""
GlowCode 2027 — Full Digital Product & Supporting File Builder + Verifier.
Generates:
  - site/config.js, tests/engine.test.mjs, .github/workflows/pages.yml, README.md
  - release/GlowCode_2027_90Day_Playbook.pdf (18-page editorial PDF)
  - release/GlowCode_2027_14Day_Reset_CheatSheet.pdf (1-page printable PDF)
  - release/GlowCode_2027_Tracker.xlsx (5-sheet auto-formula Excel/Sheets workbook)
  - release/GlowCode_2027_Notion_Library.csv (56 EN/KO meals, de-bloat drinks & routines)
  - release/glowcode-2027-v1.0.zip (complete Gumroad buyer bundle)
  - images/cover-1280x720.png & images/thumbnail-600.png (editorial Gumroad artwork)
  - release/LISTING.md (ready-to-publish Gumroad + viral social copy)
Then runs automated verification on every generated artifact.
"""

from pathlib import Path
import csv
import zipfile
from PIL import Image, ImageDraw, ImageFont
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
TESTS = ROOT / "tests"
RELEASE = ROOT / "release"
IMAGES = ROOT / "images"
WORKFLOWS = ROOT / ".github" / "workflows"

for d in (SITE, TESTS, RELEASE, IMAGES, WORKFLOWS):
    d.mkdir(parents=True, exist_ok=True)


def write_supporting_files():
    (SITE / "config.js").write_text(
        """window.GLOWCODE_CONFIG = {
  gumroadUrl: "https://playmaster72.gumroad.com/l/glowcode-2027?offer_code=CYBER40",
  offerCode: "CYBER40",
  companions: [
    {
      tag: "BODY & NUTRITION",
      price: "$9 -> $5.40",
      titleEn: "Meal Planner & Grocery Budget 2027",
      titleKo: "2027 식단 & 장보기 예산 플래너",
      descEn: "Automated weekly macro meal planner, grocery list & pantry budget.",
      descKo: "주간 식단·장보기·식비 자동 계산 엑셀/구글시트 + 15p PDF.",
      url: "https://playmaster72.gumroad.com/l/meal-planner-2027?offer_code=CYBER40"
    },
    {
      tag: "2027 LIFE OS",
      price: "$9 -> $5.40",
      titleEn: "2027 Life & Money Planner",
      titleKo: "2027 라이프 & 머니 플래너",
      descEn: "Full-year habit architecture, monthly goals & personal finance cockpit.",
      descKo: "2027 연간 습관·목표·자산 관리 올인원 플래너.",
      url: "https://playmaster72.gumroad.com/l/planner-2027?offer_code=CYBER40"
    },
    {
      tag: "DATING & CHARM",
      price: "$9 -> $5.40",
      titleEn: "LoveCode 2027 Chemistry Playbook",
      titleKo: "러브코드 2027 연애·궁합 플레이북",
      descEn: "Decode attachment style, 2-person chemistry & 64 high-attraction scripts.",
      descKo: "애착 유형·2인 궁합 분석 + 64종 실전 대화 스크립트.",
      url: "https://playmaster72.gumroad.com/l/lovecode-2027?offer_code=CYBER40"
    },
    {
      tag: "2027 DESTINY",
      price: "$12 -> $7.20",
      titleEn: "FateCard 2027 Love & Wealth Playbook",
      titleKo: "페이트카드 2027 신년 운세 플레이북",
      descEn: "12-month lunar, tarot & timing playbook for love and wealth breakthroughs.",
      descKo: "2027년 월별 연애·재물 타이밍과 사주·타로 아키타입 풀 리포트.",
      url: "https://playmaster72.gumroad.com/l/fatecard-2027?offer_code=CYBER40"
    }
  ]
};
""",
        encoding="utf-8",
    )

    (TESTS / "engine.test.mjs").write_text(
        """import test from 'node:test';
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
""",
        encoding="utf-8",
    )

    (WORKFLOWS / "pages.yml").write_text(
        """name: Deploy GlowCode 2027 to GitHub Pages

on:
  push:
    branches: ["main"]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: false

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: "20"
      - name: Run unit tests
        run: node --test tests/engine.test.mjs
      - name: Setup Pages
        uses: actions/configure-pages@v5
      - name: Upload artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: "site"
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v4
""",
        encoding="utf-8",
    )

    (ROOT / "README.md").write_text(
        """# GlowCode 2027 — Visual Aura, Color Contrast & 90-Day Glow-Up Decoder

Live bilingual (EN/KO) interactive web app: **https://quietstack-labs.github.io/glowcode-2027/**

## What's Inside
- 60-second client-side visual aura & glow-up diagnostic (8 editorial archetypes)
- Privacy-safe 9:16 Instagram/TikTok Story & 16:9 X/Threads PNG card exporter (zero weight/age/calories exposed)
- Shareable archetype link (`?a=...`) for viral friend comparisons
- Local-only Mifflin-St Jeor protein, hydration, and de-bloat calibration
- Full 90-Day Playbook Kit (18-page PDF + 5-sheet Excel/Google Sheets tracker + 56-item EN/KO Notion CSV + 1-page printable 14-day reset sheet)

## Tests
```bash
node --test tests/engine.test.mjs
```
""",
        encoding="utf-8",
    )


def build_playbook_pdf(path: Path):
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title="GlowCode 2027 — 90-Day Visual Aura & Body Recomp Playbook",
        author="QuietStack Labs",
    )
    styles = getSampleStyleSheet()
    ink = colors.HexColor("#171512")
    muted = colors.HexColor("#5C5449")
    accent = colors.HexColor("#A8452B")
    gold = colors.HexColor("#B88B4A")
    cream = colors.HexColor("#F6F1E9")
    sand = colors.HexColor("#EDE6DA")

    s_eyebrow = ParagraphStyle("Eyebrow", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=12, textColor=accent, spaceAfter=6)
    s_cover_h = ParagraphStyle("CoverH", parent=styles["Title"], fontName="Times-Bold", fontSize=30, leading=34, textColor=ink, alignment=0, spaceAfter=12)
    s_h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Times-Bold", fontSize=20, leading=24, textColor=ink, spaceAfter=10, spaceBefore=4)
    s_h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=16, textColor=accent, spaceBefore=10, spaceAfter=5)
    s_body = ParagraphStyle("Body", parent=styles["Normal"], fontName="Helvetica", fontSize=9.8, leading=14.8, textColor=ink, spaceAfter=7)
    s_muted = ParagraphStyle("Muted", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=9, leading=13.5, textColor=muted, spaceAfter=6)

    def box_table(rows, col_widths):
        t = Table(rows, colWidths=col_widths)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), ink),
            ("TEXTCOLOR", (0, 0), (-1, 0), cream),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 8.8),
            ("BACKGROUND", (0, 1), (-1, -1), cream),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [cream, sand]),
            ("TEXTCOLOR", (0, 1), (-1, -1), ink),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -1), 8.6),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6CCBC")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        return t

    story = []

    # Page 1: Cover
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("QUIETSTACK LABS · EDITION 2027 · WINTER ARC DOSSIER", s_eyebrow))
    story.append(Paragraph("GlowCode 2027:<br/>The Complete 90-Day Visual Aura,<br/>De-Bloat &amp; Body Recomp Playbook", s_cover_h))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ink, spaceBefore=6, spaceAfter=14))
    story.append(Paragraph(
        "A high-leverage, zero-fluff visual transformation manual covering all 8 GlowCode Archetypes, "
        "14-day rapid facial de-bloat calibration, evidence-based protein &amp; body recomp math, "
        "posture/jawline mechanics, wardrobe contrast geometry, and your 90-day Winter Arc execution calendar.",
        s_body,
    ))
    story.append(Spacer(1, 0.25 * inch))
    story.append(box_table([
        ["INCLUDED DELIVERABLE", "HOW TO USE IT"],
        ["1. This 18-Page Editorial Playbook PDF", "Read Pages 2-5 first, then jump to your Archetype Dossier (Pages 7-14)."],
        ["2. GlowCode_2027_Tracker.xlsx", "Enter your baseline in Tab 01; track streaks & biweekly check-ins in Tabs 02-05."],
        ["3. GlowCode_2027_Notion_Library.csv", "Import into Notion/Sheets for 56 high-protein meals, drinks & 10-min drills."],
        ["4. 14-Day Camera-Ready Reset PDF", "Print 1 copy for your mirror or fridge to lock in Week 1-2 momentum."],
    ], [2.4 * inch, 4.6 * inch]))
    story.append(Spacer(1, 0.4 * inch))
    story.append(Paragraph("Educational self-care &amp; aesthetic planning manual. Not medical advice.", s_muted))
    story.append(PageBreak())

    # Page 2: The 4-Pillar Glow Equation
    story.append(Paragraph("SECTION 01 · ARCHITECTURE", s_eyebrow))
    story.append(Paragraph("The 4-Pillar High-ROI Visual Upgrade Equation", s_h1))
    story.append(Paragraph(
        "Most 'glow-up' plans fail by Week 2 because they focus on low-ROI micro-tweaks while ignoring the four variables "
        "that account for 85% of perceived attractiveness, sharpness, and vitality in both real life and photos:",
        s_body,
    ))
    story.append(box_table([
        ["PILLAR", "VISUAL IMPACT", "FASTEST TIME TO VISIBLE SHIFT", "CORE MECHANISM"],
        ["1. Fluid &amp; Facial De-Bloat", "Jawline, eye openness, waist flatness", "48-96 hours", "Sodium-potassium ratio + 3h pre-sleep kitchen close"],
        ["2. Posture &amp; Frame Geometry", "Neck length, shoulder width, presence", "7-14 days", "Chin tucks, thoracic extension, brow/hair framing"],
        ["3. Lean Body Recomp", "Clothes drape, cheekbone definition", "3-8 weeks", "1.6-2.0g/kg protein + modest 200-300 kcal deficit + lifting"],
        ["4. Contrast &amp; Skin Barrier", "Radiant tone, zero-effort polish", "10-21 days", "3-step barrier skincare + 3-color wardrobe harmony"],
    ], [1.65 * inch, 1.85 * inch, 1.3 * inch, 2.2 * inch]))
    story.append(Spacer(1, 0.18 * inch))
    story.append(Paragraph("The Winter Arc Rule (Days 1-90)", s_h2))
    story.append(Paragraph(
        "Split your 90 days into three clean 30-day phases. Never try to overhaul diet, training, skincare, and wardrobe "
        "all on Day 1. Phase 1 (Days 1-14) eliminates morning puffiness and locks in protein + sleep. Phase 2 (Days 15-45) "
        "builds lean muscle tone and posture memory. Phase 3 (Days 46-90) refines wardrobe contrast, hair silhouette, and "
        "effortless maintenance so the glow-up becomes your permanent baseline.",
        s_body,
    ))
    story.append(PageBreak())

    # Page 3: 14-Day Rapid De-Bloat & Jawline Protocol
    story.append(Paragraph("SECTION 02 · DAYS 1-14 RAPID RESET", s_eyebrow))
    story.append(Paragraph("14-Day Facial De-Bloat &amp; Jawline Definition Protocol", s_h1))
    story.append(Paragraph(
        "Facial puffiness is rarely permanent fat; in most busy adults it is overnight fluid retention driven by late "
        "salty dinners, low potassium intake, shallow mouth-breathing, and elevated evening cortisol.",
        s_body,
    ))
    story.append(box_table([
        ["TIME WINDOW", "EXACT ACTION (10 MINUTES TOTAL)", "WHY IT WORKS"],
        ["07:00 Wake", "500ml water + pinch of mineral salt/lemon BEFORE coffee", "Restores vasopressin balance & clears overnight puffiness"],
        ["07:10 AM", "60s cool water splash + 4-min gentle downward neck/jaw sweep", "Encourages superficial lymphatic drainage along sternocleidomastoid"],
        ["12:30 Lunch", "Anchor plate with 35g+ protein + 1 potassium food (avocado/spinach/kiwi)", "Potassium offsets extracellular sodium retention"],
        ["18:30 Dinner", "High-protein, low-sauce dinner; stop heavy sodium by 19:00", "Prevents overnight periorbital & jawline water shift"],
        ["21:30 Wind-Down", "15-min walk + 3x12 chin tucks + nasal breathing check", "Lowers evening glucose/cortisol & aligns cervical posture"],
    ], [1.2 * inch, 3.1 * inch, 2.7 * inch]))
    story.append(Spacer(1, 0.14 * inch))
    story.append(Paragraph("Posture &amp; Camera Angle Multiplier", s_h2))
    story.append(Paragraph(
        "Forward head posture ('tech-neck') compresses submental tissue by 15-25%, creating an artificial double chin even "
        "at low body fat. Perform 3 sets of 12 slow wall chin-tucks and 10 wall angels daily. Keep tongue posture lightly "
        "resting on the upper palate with lips sealed and teeth slightly apart (zero jaw clenching).",
        s_body,
    ))
    story.append(PageBreak())

    # Page 4: Body Recomp & Protein Architecture
    story.append(Paragraph("SECTION 03 · NUTRITION &amp; RECOMP MATH", s_eyebrow))
    story.append(Paragraph("Zero-Crash Body Recomp &amp; High-Protein Architecture", s_h1))
    story.append(Paragraph(
        "Crash dieting flattens muscle fullness, dulls skin collagen, and triggers rebound water retention. True visual "
        "transformation comes from holding protein high while keeping a calm, sustainable 200-300 kcal daily deficit.",
        s_body,
    ))
    story.append(box_table([
        ["PARAMETER", "FORMULA / TARGET", "PRACTICAL EXECUTION"],
        ["BMR Baseline", "Mifflin-St Jeor (auto-calculated in Tracker Tab 01)", "Recalculate only every 30 days—never obsess daily"],
        ["Daily Protein", "1.6g to 2.0g per kg of body weight", "Split into 3 anchors of 30-45g (eggs/Greek yogurt/chicken/tofu/whey)"],
        ["Daily Deficit", "TDEE minus 200-300 kcal (never extreme)", "Preserves facial collagen & energy while trimming waist"],
        ["NEAT Movement", "8,500-10,000 steps/day", "Two 15-min post-meal walks add ~3,200 steps painlessly"],
        ["Resistance Work", "3x/week x 35-45 min compound focus", "Upper back, shoulders, glutes, core = highest aesthetic ROI"],
    ], [1.4 * inch, 2.4 * inch, 3.2 * inch]))
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("The 2-Lunch Standard", s_h2))
    story.append(Paragraph(
        "Decision fatigue destroys weekday nutrition. Pick two repeatable 40g-protein weekday lunches from the included "
        "56-item CSV library (for example: Seared Salmon &amp; Avocado Rice Bowl, or Lemon Herb Chicken &amp; Quinoa Crunch). "
        "Keep dinners flexible and social so the system works effortlessly for 90+ days.",
        s_body,
    ))
    story.append(PageBreak())

    # Page 5: Barrier-First Glass Skin System
    story.append(Paragraph("SECTION 04 · SKIN &amp; LIGHTING", s_eyebrow))
    story.append(Paragraph("Barrier-First Glass-Skin Routine &amp; Real-Life Lighting", s_h1))
    story.append(Paragraph(
        "Over-exfoliating with 7 mismatched serums creates chronic micro-inflammation and dullness. For 30 days, strip "
        "back to a high-craft barrier routine that restores light reflection across cheeks and forehead.",
        s_body,
    ))
    story.append(box_table([
        ["STEP", "MORNING (3 MIN)", "EVENING (4 MIN)"],
        ["1. Cleanse", "Lukewarm water or low-pH gentle gel", "Oil/balm remove SPF + gentle water-based cleanse"],
        ["2. Treat", "Hydrating panthenol/niacinamide essence (optional)", "Retinoid 2-3x/wk OR gentle PHA 1x/wk (never stack both)"],
        ["3. Seal", "Ceramide barrier lotion + broad-spectrum SPF 50", "Ceramide cream + lip balm + clean silk/cotton pillowcase"],
    ], [1.1 * inch, 2.95 * inch, 2.95 * inch]))
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("Internal Skin Glow Drivers", s_h2))
    story.append(Paragraph(
        "Pair topical simplicity with three internal levers: (1) 2.2-3.0L water + electrolytes, (2) 7.5 hours consistent "
        "sleep window (growth-hormone skin repair peaks in deep sleep cycles 1-2), and (3) omega-3 + vitamin C produce daily.",
        s_body,
    ))
    story.append(PageBreak())

    # Page 6: Wardrobe Contrast & Visual Framing
    story.append(Paragraph("SECTION 05 · VISUAL CONTRAST &amp; GROOMING", s_eyebrow))
    story.append(Paragraph("Contrast Mapping, Hair Architecture &amp; Capsule ROI", s_h1))
    story.append(Paragraph(
        "Colors near your collarbone act as a physical reflector onto your jawline and under-eyes. Matching garment "
        "contrast to your natural hair-skin contrast makes you look instantly more rested without changing a single feature.",
        s_body,
    ))
    story.append(box_table([
        ["CONTRAST LEVEL", "BEST NEAR-FACE COLORS", "AVOID NEAR FACE", "KEY STYLING RULE"],
        ["High Contrast", "Obsidian black, crisp chalk ivory, deep espresso, terracotta", "Muddy beige, washed pastels", "Pair light + dark deliberately; keep lines sharp"],
        ["Medium Contrast", "Charcoal, warm stone, olive pine, camel, navy", "Harsh neon, optic stark white", "Layer tonal textures (knit + wool + crisp cotton)"],
        ["Soft / Muted", "Oat linen, champagne, sage, dusty rose, warm taupe", "Jet black right under chin", "Choose matte/brushed fabrics and warm subtle jewelry"],
    ], [1.3 * inch, 2.1 * inch, 1.55 * inch, 2.05 * inch]))
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("The Top-3 Grooming ROI Checklist", s_h2))
    story.append(Paragraph(
        "1) Eyebrow geometry: clean stray hairs below the arch while keeping natural density for youthful framing. "
        "2) Hair silhouette: book a precision cut every 5-7 weeks that balances cheekbone width. "
        "3) Fabric weight &amp; hem fit: tailored sleeves and heavier drape fabrics immediately upgrade perceived posture.",
        s_body,
    ))
    story.append(PageBreak())

    # Pages 7-14: 8 Archetype Dossiers (1 dedicated page per archetype = 8 pages)
    archetype_pages = [
        ("GC-01", "Quiet Luxury Sculptor", "Espresso (#1C1917) · Alabaster (#EAE3D5) · Warm Bronze (#8E6B4F)",
         "Sharp jawline, calm presence, zero visual clutter.",
         "Morning lymphatic jawline sweep + evening sodium cutoff + structured neutral tailoring.",
         "3x/week upper-back & core strength + 9,000 steps; high-protein Mediterranean bowls.",
         "Unstructured heavy-drape blazer, crisp matte tee, clean leather loafers, minimal brushed-gold/steel watch."),
        ("GC-02", "Glass-Skin Minimalist", "Charcoal Silk (#2D2A26) · Ivory Dew (#F3EDE4) · Soft Rose (#C79A85)",
         "Reflective skin barrier, calm rested eyes, airy modern polish.",
         "3-step ceramide/SPF barrier reset + 14-day liquid-sugar cutoff + 45-min pre-sleep screen sunset.",
         "Pilates/resistance 3x/wk + daily daylight walks + omega-3 & polyphenol meals.",
         "Soft ivory/taupe knits near face, clean sleek hair finish, dewy hydrating balm over heavy matte powder."),
        ("GC-03", "High-Contrast Editorial", "Obsidian (#111111) · Chalk White (#F8F6F2) · Terracotta (#A83D2D)",
         "Instant camera magnetism through sharp framing and deliberate contrast.",
         "Precision brow & hairline framing + high-contrast neckline pairing + daily thoracic wall angels.",
         "Athletic posture training (face pulls, rows, lateral raises) + lean protein targets.",
         "Crisp monochrome base with one intentional architectural piece or terracotta accent."),
        ("GC-04", "Athletic Lean Kinetic", "Deep Slate (#1B262C) · Stone Cream (#EDE9E0) · Pine (#4F705B)",
         "Energized athletic silhouette, sculpted shoulder-to-waist line, high vitality.",
         "Hit 1.8g/kg protein daily + 3x progressive compound sessions + 2 standardized weekday lunches.",
         "8,500-10,000 steps + electrolyte hydration + 7.5h recovery sleep.",
         "Tailored athletic-cut trousers, structured heavyweight tees, clean monochrome trainers."),
        ("GC-05", "Golden-Hour Muse", "Warm Cocoa (#3B281E) · Champagne (#F6ECD9) · Amber Gold (#C88A3B)",
         "Warm radiance, rested symmetry, approachable magnetism in natural light.",
         "10-min morning outdoor sunlight + warm-undertone palette swap + nightly hair/lip moisture seal.",
         "Balanced lean recomp without harsh restriction + colorful anti-inflammatory plates.",
         "Champagne, camel, cocoa, and warm gold hardware; soft movement in hair silhouette."),
        ("GC-06", "Monochrome Architect", "Graphite (#22252A) · Warm Mist (#E6E4DF) · Steel (#6C7680)",
         "Compounding polish built through repeatable 20-minute systems.",
         "7-piece core capsule wardrobe + 90-day non-negotiable habit grid + biweekly same-light photo audit.",
         "Structured 30-min workouts on fixed days (Mon/Wed/Fri) + automated grocery list.",
         "Graphite, stone, and steel tones; precision hems and zero visual clutter."),
        ("GC-07", "De-Bloat Reset Strategist", "Forest Ink (#25302B) · Oat Linen (#EFECE4) · Sage (#7B9A84)",
         "Fastest 14-day facial and waist transformation through fluid &amp; gut calm.",
         "3-hour pre-sleep kitchen close + potassium-forward lunches + nightly 5-min diaphragm breathing.",
         "Gentle strength + 20-min post-meal walks + low-bloat whole-food protein anchors.",
         "Breathable natural fabrics (linen, cotton twill) in forest, oat, and sage tones."),
        ("GC-08", "Radiant High-Energy Icon", "Plum Espresso (#2A1F24) · Silk Cream (#F5ECE6) · Terracotta Rose (#B85A4B)",
         "Full-stack 2027 reinvention uniting body recomp, skin clarity, and bold aura.",
         "Big-3 stack (1.8g/kg protein + 30m movement + 7.5h sleep) + hair/footwear/scent signature upgrade.",
         "Run 14-Day Camera-Ready Reset first, then progressive 60-day body &amp; style refinement.",
         "Intentional elevated silhouettes, refined fragrance signature, confident open-shoulder carriage."),
    ]

    for code, name, pal, essence, lever, nutrition, style_note in archetype_pages:
        story.append(Paragraph(f"ARCHETYPE DOSSIER · {code}", s_eyebrow))
        story.append(Paragraph(name, s_h1))
        story.append(Paragraph(f"<b>Signature Palette:</b> {pal}", s_muted))
        story.append(HRFlowable(width="100%", thickness=0.8, color=gold, spaceBefore=2, spaceAfter=10))
        story.append(Paragraph(f"<b>Visual Essence:</b> {essence}", s_body))
        story.append(box_table([
            ["UPGRADE DOMAIN", "EXACT 90-DAY PROTOCOL"],
            ["Primary High-ROI Lever", lever],
            ["Body &amp; Nutrition Engine", nutrition],
            ["Wardrobe &amp; Grooming Signature", style_note],
            ["Biweekly Check-In KPI", "Same window daylight photo + waist measure + morning energy score (1-10)"],
        ], [2.0 * inch, 5.0 * inch]))
        story.append(Spacer(1, 0.16 * inch))
        story.append(Paragraph("14-Day Quick Wins for This Archetype", s_h2))
        story.append(Paragraph(
            "Days 1-4: Lock morning 500ml hydration, 19:00 sodium moderation, and 10-min posture drill. "
            "Days 5-10: Audit 5 most-worn tops against your Signature Palette above; lock 2 weekday high-protein lunches. "
            "Days 11-14: Capture standardized daylight comparison photo and review your 90-Day Tracker completion score.",
            s_body,
        ))
        story.append(PageBreak())

    # Page 15: 90-Day Winter Arc Execution Roadmap
    story.append(Paragraph("SECTION 06 · 90-DAY EXECUTION", s_eyebrow))
    story.append(Paragraph("The 90-Day Winter Arc Execution Roadmap", s_h1))
    story.append(box_table([
        ["PHASE", "PRIMARY FOCUS", "NON-NEGOTIABLE DAILY 3", "MILESTONE CHECKPOINT"],
        ["Days 1-14\nDe-Bloat Reset", "Drop water retention &amp; build instant visible proof", "500ml AM water · 1.6g/kg protein · 3h pre-sleep kitchen close", "Sharper morning jawline, calmer digestion, Day 14 photo"],
        ["Days 15-45\nLean Recomp", "Tighten waist, build shoulder/back posture tone", "3x/wk lifting · 8,500+ steps · 3-step barrier skincare", "Clothes drape cleaner, +20% workout strength, calm skin"],
        ["Days 46-75\nVisual Framing", "Align hair silhouette, brows &amp; 7-piece contrast capsule", "Palette audit · 10-min posture · 7.5h sleep anchor", "Effortless 5-min morning dressing, cohesive visual aura"],
        ["Days 76-90\nLock-In Baseline", "Convert habits into automatic 2027 identity", "Biweekly photo check · 85%+ tracker streak · social flex", "Permanent 2027 baseline with zero willpower drain"],
    ], [1.2 * inch, 1.75 * inch, 2.25 * inch, 1.8 * inch]))
    story.append(PageBreak())

    # Page 16: Camera-Ready Photography & Lighting Guide
    story.append(Paragraph("SECTION 07 · CAMERA &amp; PRESENCE", s_eyebrow))
    story.append(Paragraph("Real-Life &amp; Camera Presence: Lighting, Angles &amp; Micro-Habits", s_h1))
    story.append(Paragraph(
        "Even top models look flat under harsh overhead fluorescent lights. Use these five physics-backed adjustments "
        "for instant 2x improvement in video calls, portraits, and biweekly check-in photos:",
        s_body,
    ))
    story.append(box_table([
        ["VARIABLE", "AMATEUR MISTAKE", "EDITORIAL UPGRADE"],
        ["Lighting Angle", "Overhead ceiling downlights (deep under-eye shadows)", "Face a window at 30-45 degrees; diffuse harsh direct sun"],
        ["Lens Distance", "Wide-angle 1x phone lens held 30cm away (distorts center)", "Step back and use 2x/50mm equivalent lens at eye level"],
        ["Jawline Cue", "Pulling chin straight back into neck", "Gently extend forehead 1cm forward &amp; slightly down ('turtle subtle')"],
        ["Shoulder Line", "Square flat shoulders facing lens dead-on", "Angle torso 20 degrees, drop shoulders down and back"],
        ["Pre-Photo 24h", "Salty late dinner + dehydration", "Normal potassium-rich meals + 2.5L water + 8h sleep"],
    ], [1.35 * inch, 2.55 * inch, 3.1 * inch]))
    story.append(PageBreak())

    # Page 17: Troubleshooting Plateaus & Slip-Ups
    story.append(Paragraph("SECTION 08 · RESILIENCE", s_eyebrow))
    story.append(Paragraph("Troubleshooting Plateaus, Social Dinners &amp; Missed Days", s_h1))
    story.append(box_table([
        ["SCENARIO", "WHY IT HAPPENS", "EXACT 24-HOUR RECOVERY PROTOCOL"],
        ["Woke up puffy after salty dinner", "Extracellular water shift (+0.5-1.5kg temporary)", "Do NOT starve. Drink 600ml water, walk 25 min, eat normal protein + potassium greens."],
        ["Scale stalled for 10 days", "Muscle glycogen / menstrual cycle / hidden cooking oils", "Audit liquid calories &amp; oils for 3 days; check waist cm + daylight photos instead of scale alone."],
        ["Missed 3 days of routine", "All-or-nothing perfectionism trap", "Use the 'Minimum Viable Glow' rule: hit protein + 10-min walk today. Never miss twice."],
        ["Skin suddenly irritated", "Stacked too many new actives at once", "Pause all exfoliants/retinoids for 7 days; run cleanser + ceramide cream + SPF only."],
    ], [1.65 * inch, 2.05 * inch, 3.3 * inch]))
    story.append(PageBreak())

    # Page 18: Bilingual Korean Executive Summary & Quick-Start Checklist
    story.append(Paragraph("SECTION 09 · KOREAN EXECUTIVE SUMMARY &amp; START", s_eyebrow))
    story.append(Paragraph("Quick-Start Launch Sheet (EN / KR Summary)", s_h1))
    story.append(Paragraph(
        "You now have everything needed to run your 90-day Winter Arc without guesswork. Open GlowCode_2027_Tracker.xlsx "
        "today, complete Tab 01 in 3 minutes, print the 1-page 14-Day Reset sheet, and take your Day 1 daylight baseline photo.",
        s_body,
    ))
    story.append(box_table([
        ["DAY 1 ACTION (10 MINUTES)", "INCLUDED FILE", "TARGET OUTCOME"],
        ["1. Enter height/weight/activity to get exact kcal &amp; protein", "GlowCode_2027_Tracker.xlsx (Tab 01)", "Zero-guesswork daily nutrition targets"],
        ["2. Pick 2 weekday lunches &amp; 2 de-bloat drinks", "GlowCode_2027_Notion_Library.csv", "Removes weekday diet decision fatigue"],
        ["3. Pin 14-Day Reset sheet to mirror or desk", "GlowCode_2027_14Day_Reset_CheatSheet.pdf", "Visual daily trigger for morning &amp; evening wins"],
        ["4. Save your 9:16 GlowCode card &amp; log Day 1", "quietstack-labs.github.io/glowcode-2027", "Locks in public/private 90-day commitment"],
    ], [2.45 * inch, 2.35 * inch, 2.2 * inch]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph(
        "<b>KR Quick-Start Note:</b> 1) Tracker 엑셀 01번 탭에 기본 수치를 입력해 나만의 하루 단백질·칼로리·수분 목표를 확인하세요. "
        "2) Notion CSV 파일(한/영 56종)에서 평일 고단백 점심 2가지를 고정하세요. "
        "3) 14일 카메라-레디 리셋 1페이지 PDF를 출력해 첫 2주 부기·자세 변화를 먼저 체감한 뒤 90일 루틴으로 확장하세요.",
        s_muted,
    ))

    def on_page(canvas, doc_obj):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#DDD4C6"))
        canvas.setLineWidth(0.6)
        canvas.line(0.72 * inch, 0.55 * inch, letter[0] - 0.72 * inch, 0.55 * inch)
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(muted)
        canvas.drawString(0.72 * inch, 0.38 * inch, "GLOWCODE 2027 · 90-DAY PLAYBOOK · QUIETSTACK LABS")
        canvas.drawRightString(letter[0] - 0.72 * inch, 0.38 * inch, f"PAGE {doc_obj.page} / 18")
        canvas.restoreState()

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


def build_cheatsheet_pdf(path: Path):
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.55 * inch,
        rightMargin=0.55 * inch,
        topMargin=0.52 * inch,
        bottomMargin=0.5 * inch,
        title="GlowCode 2027 — 14-Day Camera-Ready Reset Cheat Sheet",
    )
    styles = getSampleStyleSheet()
    ink = colors.HexColor("#171512")
    accent = colors.HexColor("#A8452B")
    cream = colors.HexColor("#F6F1E9")
    sand = colors.HexColor("#EDE6DA")

    s_top = ParagraphStyle("Top", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, textColor=accent, spaceAfter=3)
    s_title = ParagraphStyle("T", parent=styles["Title"], fontName="Times-Bold", fontSize=20, leading=22, textColor=ink, alignment=0, spaceAfter=6)
    s_sub = ParagraphStyle("Sub", parent=styles["Normal"], fontName="Helvetica", fontSize=8.8, leading=12.5, textColor=colors.HexColor("#5C5449"), spaceAfter=10)

    story = [
        Paragraph("PRINTABLE MIRROR SHEET · GLOWCODE 2027", s_top),
        Paragraph("14-Day Camera-Ready Glow-Up Reset Checklist", s_title),
        Paragraph("Check off the 6 daily anchors for 14 consecutive days. Focus on fluid calm, protein precision, posture, and skin barrier.", s_sub),
    ]

    rows = [
        ["DAILY ANCHOR", "EXACT STANDARD", "D1-D3", "D4-D7", "D8-D10", "D11-D14"],
        ["1. AM De-Bloat", "500ml water + 4-min cool jaw/neck sweep before coffee", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
        ["2. Protein First", "Hit 1.6-1.8g/kg protein across 3 anchored meals", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
        ["3. Potassium + Water", "2.4L+ water + 1 potassium-rich green/fruit serving", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
        ["4. Posture &amp; Steps", "8,500+ steps + 3x12 chin tucks + 10 wall angels", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
        ["5. Barrier Skin", "Gentle cleanse + ceramide cream + AM SPF 50", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
        ["6. Kitchen Close", "Stop heavy sodium/meals 3h pre-sleep; 7.5h sleep", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]", "[ ] [ ] [ ]", "[ ] [ ] [ ] [ ]"],
    ]
    t = Table(rows, colWidths=[1.35 * inch, 2.75 * inch, 0.78 * inch, 0.96 * inch, 0.78 * inch, 0.78 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ink),
        ("TEXTCOLOR", (0, 0), (-1, 0), cream),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7.8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [cream, sand]),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CFC5B6")),
        ("ALIGN", (2, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2 * inch))

    milestones = [
        ["CHECKPOINT", "EXPECTED VISIBLE WIN", "NOTES / WAIST / ENERGY"],
        ["Day 1 Baseline", "Take front + 3/4 daylight photo near window (2x lens)", "Waist: _____ cm   Energy: ___/10"],
        ["Day 4 Fluid Shift", "Less morning eye/jaw puffiness, cleaner digestion", "Noticeable change: _______________"],
        ["Day 10 Frame Shift", "Sharper collarbone/posture line, calmer skin tone", "Noticeable change: _______________"],
        ["Day 14 Comparison", "Repeat exact Day 1 daylight photo &amp; compare side-by-side", "Waist: _____ cm   Streak: ___/84"],
    ]
    t2 = Table(milestones, colWidths=[1.4 * inch, 3.2 * inch, 2.8 * inch])
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), accent),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [cream, sand]),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.2),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CFC5B6")),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(t2)
    story.append(Spacer(1, 0.16 * inch))
    story.append(Paragraph("GlowCode 2027 · quietstack-labs.github.io/glowcode-2027 · Educational self-care checklist.", s_sub))
    doc.build(story)


def build_tracker_xlsx(path: Path):
    wb = openpyxl.Workbook()
    header_fill = PatternFill("solid", fgColor="171512")
    sub_fill = PatternFill("solid", fgColor="EDE6DA")
    accent_fill = PatternFill("solid", fgColor="A8452B")
    cream_fill = PatternFill("solid", fgColor="F6F1E9")
    h_font = Font(name="Calibri", size=11, bold=True, color="F6F1E9")
    t_font = Font(name="Calibri", size=14, bold=True, color="171512")
    b_font = Font(name="Calibri", size=10, bold=True, color="171512")
    n_font = Font(name="Calibri", size=10, color="171512")
    thin = Side(style="thin", color="D6CCBC")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_header(ws, row_idx, max_col):
        for c in range(1, max_col + 1):
            cell = ws.cell(row=row_idx, column=c)
            cell.fill = header_fill
            cell.font = h_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border

    # Sheet 1: 01_Macro_Recomp_Calc
    ws1 = wb.active
    ws1.title = "01_Macro_Recomp_Calc"
    ws1["A1"] = "GLOWCODE 2027 — PRECISION MACRO, RECOMP & DE-BLOAT CALCULATOR"
    ws1["A1"].font = t_font
    ws1["A2"] = "Edit yellow/cream input cells (B5:B10). All targets update automatically."
    ws1["A2"].font = Font(name="Calibri", size=9.5, italic=True, color="5C5449")

    ws1.append([])
    ws1.append(["INPUT PARAMETER", "YOUR VALUE", "UNIT / OPTIONS", "NOTES"])
    style_header(ws1, 4, 4)

    inputs = [
        ("Height", 170, "cm", "e.g., 165-185"),
        ("Current Weight", 64, "kg", "Morning fasted weight"),
        ("Age", 28, "years", "18-75"),
        ("Sex Baseline (M/F)", "F", "M or F", "Used only for Mifflin-St Jeor offset"),
        ("Activity Multiplier", 1.55, "1.2 / 1.375 / 1.55 / 1.725", "1.55 = 3x workouts + 8,500 steps"),
        ("Daily Calorie Deficit", 250, "kcal", "Recommended: 200-300 kcal (no crash diet)"),
    ]
    for r_i, row in enumerate(inputs, start=5):
        for c_i, val in enumerate(row, start=1):
            cell = ws1.cell(row=r_i, column=c_i, value=val)
            cell.font = b_font if c_i == 2 else n_font
            cell.fill = cream_fill if c_i == 2 else PatternFill("solid", fgColor="FFFFFF")
            cell.border = border

    ws1.cell(row=12, column=1, value="AUTO-CALCULATED DAILY GLOW TARGETS").font = b_font
    ws1.append(["METRIC", "DAILY TARGET", "UNIT", "FORMULA BASIS"])
    style_header(ws1, 13, 4)

    calcs = [
        ("Estimated BMR", '=ROUND(10*B6 + 6.25*B5 - 5*B7 + IF(UPPER(B8)="M",5,-161), 0)', "kcal/day", "Mifflin-St Jeor equation"),
        ("Maintenance TDEE", "=ROUND(B14*B9, 0)", "kcal/day", "BMR x Activity Multiplier"),
        ("Lean Recomp Calorie Target", "=MAX(1250, B15-B10)", "kcal/day", "Sustainable fat-loss / recomp floor"),
        ("Daily Protein Target (1.8g/kg)", "=ROUND(B6*1.8, 0)", "grams/day", "Protects lean muscle & skin fullness"),
        ("Healthy Fat Floor (0.8g/kg)", "=ROUND(B6*0.8, 0)", "grams/day", "Hormone & skin barrier support"),
        ("Remaining Carbs Budget", "=MAX(60, ROUND((B16 - B17*4 - B18*9)/4, 0))", "grams/day", "Fuels workouts & calm sleep"),
        ("Daily Hydration Target", "=ROUND(B6*0.036, 1)", "Liters/day", "36ml per kg body weight"),
        ("De-Bloat Sodium Ceiling", 1900, "mg/day", "Keep evening meal light on sauces"),
    ]
    for r_i, row in enumerate(calcs, start=14):
        for c_i, val in enumerate(row, start=1):
            cell = ws1.cell(row=r_i, column=c_i, value=val)
            cell.font = b_font if c_i == 2 else n_font
            cell.fill = sub_fill if c_i == 2 else PatternFill("solid", fgColor="FFFFFF")
            cell.border = border

    # Sheet 2: 02_90Day_Habit_Matrix
    ws2 = wb.create_sheet("02_90Day_Habit_Matrix")
    ws2["A1"] = "90-DAY WINTER ARC HABIT MATRIX (ENTER 1 FOR DONE, 0 FOR MISSED)"
    ws2["A1"].font = t_font
    ws2.append([])
    headers2 = ["Day", "Phase", "AM De-Bloat", "Protein Hit", "Hydration 2.4L+", "8.5k Steps / Lift", "Barrier Skin", "Kitchen Close 3h", "Daily Score %"]
    ws2.append(headers2)
    style_header(ws2, 3, len(headers2))
    for day in range(1, 91):
        phase = "P1: Reset" if day <= 14 else ("P2: Recomp" if day <= 45 else ("P3: Frame" if day <= 75 else "P4: Lock-In"))
        r_idx = day + 3
        sample = [1, 1, 1, 1, 1, 1] if day <= 3 else [0, 0, 0, 0, 0, 0]
        row_vals = [day, phase] + sample + [f"=ROUND(SUM(C{r_idx}:H{r_idx})/6*100, 0)"]
        ws2.append(row_vals)
        for c_i in range(1, 10):
            cell = ws2.cell(row=r_idx, column=c_i)
            cell.font = n_font
            cell.border = border
            cell.alignment = Alignment(horizontal="center")

    ws2["K3"] = "OVERALL SUMMARY"
    ws2["K3"].fill = accent_fill
    ws2["K3"].font = h_font
    ws2["K4"] = "Total Habit Wins"
    ws2["L4"] = "=SUM(C4:H93)"
    ws2["K5"] = "90-Day Completion %"
    ws2["L5"] = "=ROUND(SUM(C4:H93)/540*100, 1)"
    ws2["K6"] = "Perfect 100% Days"
    ws2["L6"] = '=COUNTIF(I4:I93, 100)'
    for r_i in range(4, 7):
        ws2.cell(row=r_i, column=11).font = b_font
        ws2.cell(row=r_i, column=12).font = b_font
        ws2.cell(row=r_i, column=12).fill = cream_fill

    # Sheet 3: 03_Face_Skin_Posture_Log
    ws3 = wb.create_sheet("03_Face_Skin_Posture_Log")
    ws3["A1"] = "FACE DE-BLOAT, SKIN BARRIER & POSTURE CORRELATION LOG"
    ws3["A1"].font = t_font
    ws3.append([])
    headers3 = ["Week", "Morning Puffiness (1-5 Low=Best)", "Skin Clarity (1-10)", "Posture Drills Done (/7)", "Avg Sleep (hrs)", "Top Trigger / Win Note"]
    ws3.append(headers3)
    style_header(ws3, 3, len(headers3))
    for w in range(1, 14):
        r_idx = w + 3
        vals = [f"Week {w}", 3 if w == 1 else "", 7 if w == 1 else "", 5 if w == 1 else "", 7.5 if w == 1 else "", "Baseline week" if w == 1 else ""]
        ws3.append(vals)
        for c_i in range(1, 7):
            ws3.cell(row=r_idx, column=c_i).border = border
    ws3["A18"] = "13-Week Averages"
    ws3["A18"].font = b_font
    ws3["B18"] = "=IFERROR(ROUND(AVERAGE(B4:B16),2),0)"
    ws3["C18"] = "=IFERROR(ROUND(AVERAGE(C4:C16),2),0)"
    ws3["D18"] = "=IFERROR(ROUND(AVERAGE(D4:D16),2),0)"
    ws3["E18"] = "=IFERROR(ROUND(AVERAGE(E4:E16),2),0)"

    # Sheet 4: 04_Wardrobe_Color_Audit
    ws4 = wb.create_sheet("04_Wardrobe_Color_Audit")
    ws4["A1"] = "SIGNATURE PALETTE & CAPSULE WARDROBE ROI AUDIT"
    ws4["A1"].font = t_font
    ws4.append([])
    headers4 = ["Item Category", "Owned / Needed", "Matches Palette (Y/N)", "Fit Score (1-10)", "Estimated Cost ($)", "Upgrade Priority"]
    ws4.append(headers4)
    style_header(ws4, 3, len(headers4))
    wardrobe_rows = [
        ("Structured Outer / Blazer", "Owned", "Y", 8, 0, "Keep"),
        ("Heavyweight Neutral Top #1", "Needed", "Y", 9, 45, "High"),
        ("Tailored Trouser / Denim", "Owned", "Y", 8, 0, "Hem Tailor"),
        ("Clean Minimal Footwear", "Needed", "Y", 9, 110, "High"),
        ("Precision Haircut &amp; Brow Frame", "Recurring", "Y", 10, 55, "Highest ROI"),
        ("Everyday Signature Fragrance", "Optional", "Y", 8, 85, "Medium"),
    ]
    for r_i, row in enumerate(wardrobe_rows, start=4):
        ws4.append(list(row))
        for c_i in range(1, 7):
            ws4.cell(row=r_i, column=c_i).border = border
    ws4["D11"] = "Total Planned Budget ($)"
    ws4["D11"].font = b_font
    ws4["E11"] = "=SUM(E4:E9)"
    ws4["E11"].font = b_font
    ws4["E11"].fill = cream_fill

    # Sheet 5: 05_Biweekly_Checkin
    ws5 = wb.create_sheet("05_Biweekly_Checkin")
    ws5["A1"] = "BIWEEKLY TRANSFORMATION CHECK-IN DASHBOARD (SAME DAYLIGHT & ANGLE)"
    ws5["A1"].font = t_font
    ws5.append([])
    headers5 = ["Checkpoint", "Date", "Weight (kg)", "Waist (cm)", "Waist Delta (cm)", "Energy (1-10)", "Photo Taken (Y/N)", "Key Observation"]
    ws5.append(headers5)
    style_header(ws5, 3, len(headers5))
    checks = ["Day 1 Baseline", "Day 14 Reset", "Day 28", "Day 42", "Day 56", "Day 70", "Day 90 Final"]
    for idx, label in enumerate(checks, start=4):
        delta_formula = 0 if idx == 4 else f'=IF(D{idx}="", "", ROUND(D{idx}-$D$4, 1))'
        ws5.append([label, "", 64 if idx == 4 else "", 74 if idx == 4 else "", delta_formula, 7 if idx == 4 else "", "Y" if idx == 4 else "", ""])
        for c_i in range(1, 9):
            ws5.cell(row=idx, column=c_i).border = border

    for ws in wb.worksheets:
        for col in ws.columns:
            max_len = max((len(str(c.value or "")) for c in col), default=10)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 3, 13), 42)
        ws.views.sheetView[0].showGridLines = True

    wb.save(path)


def build_notion_csv(path: Path):
    rows = [
        # High-Protein Meals (20)
        ("Meal", "High-Protein Breakfast", "Greek Yogurt Berry & Chia Bowl", "그릭요거트 베리 치아 볼", "34g", "390", "8 min", "Low-sodium, potassium-rich start"),
        ("Meal", "High-Protein Breakfast", "3-Egg Spinach & Feta Fold + Kiwi", "시금치 페타 3계란 오믈렛 + 키위", "29g", "370", "10 min", "Vitamin C + collagen cofactor"),
        ("Meal", "High-Protein Breakfast", "Smoked Salmon Avocado Sourdough", "훈제연어 아보카도 사워도우", "31g", "440", "7 min", "Omega-3 skin barrier boost"),
        ("Meal", "High-Protein Breakfast", "Matcha Whey Protein Iced Latte + Boiled Eggs", "말차 프로틴 아이스라떼 + 삶은 계란 2개", "38g", "310", "5 min", "Zero-friction busy morning"),
        ("Meal", "High-Protein Breakfast", "Silken Tofu & Scallion Savory Bowl", "연두부 파간장 고단백 볼", "26g", "330", "6 min", "Light digestion, gentle sodium"),
        ("Meal", "Weekday Lunch Anchor", "Seared Salmon & Avocado Rice Bowl", "연어 구이 아보카도 포케 볼", "42g", "540", "15 min", "Signature Glass-Skin lunch"),
        ("Meal", "Weekday Lunch Anchor", "Lemon Herb Chicken & Quinoa Crunch", "레몬 허브 치킨 퀴노아 볼", "45g", "510", "15 min", "Lean recomp staple"),
        ("Meal", "Weekday Lunch Anchor", "Korean Beef & Cucumber Bibim-Protein Bowl", "소고기 오이 고단백 비빔볼 (저염)", "41g", "520", "14 min", "Use minimal gochujang for low bloat"),
        ("Meal", "Weekday Lunch Anchor", "Garlic Shrimp & Zucchini Noodle Toss", "갈릭 쉬림프 애호박 누들", "39g", "410", "12 min", "Ultra-light afternoon energy"),
        ("Meal", "Weekday Lunch Anchor", "Crispy Tofu Edamame Sesame Salad", "바삭 두부 에다마메 참깨 샐러드", "33g", "450", "12 min", "Plant-based protein anchor"),
        ("Meal", "Weekday Lunch Anchor", "Turkey Avocado Lettuce Wraps + Sweet Potato", "터키 아보카도 랩 + 고구마", "40g", "480", "10 min", "High potassium de-bloat combo"),
        ("Meal", "Weekday Lunch Anchor", "Tuna & White Bean Mediterranean Plate", "참치 화이트빈 지중해 플레이트", "43g", "470", "8 min", "No-cook office lunch"),
        ("Meal", "Low-Bloat Dinner", "Miso-Glazed Cod & Steamed Bok Choy", "저염 미소 대구구이 & 청경채", "38g", "390", "15 min", "Easy overnight digestion"),
        ("Meal", "Low-Bloat Dinner", "Grilled Chicken Breast & Roasted Asparagus", "그릴드 치킨 & 아스파라거스 구이", "44g", "420", "15 min", "Natural diuretic veggies"),
        ("Meal", "Low-Bloat Dinner", "Herb Baked Sea Bass & Fennel Salad", "허브 농어 오븐구이 & 펜넬 샐러드", "37g", "400", "18 min", "Clean skin & zero heaviness"),
        ("Meal", "Low-Bloat Dinner", "Lean Sirloin Steak & Arugula Lemon Salad", "안심 스테이크 & 루꼴라 레몬 샐러드", "46g", "490", "14 min", "Iron + zinc vitality plate"),
        ("Meal", "Low-Bloat Dinner", "Soft-Boiled Eggs, Chicken & Pumpkin Soup", "단호박 닭가슴살 크림리스 수프", "36g", "380", "15 min", "Warm potassium-rich Winter Arc dinner"),
        ("Meal", "Smart Snack", "Cottage Cheese + Pineapple + Pistachios", "코티지 치즈 + 파인애플 + 피스타치오", "22g", "240", "2 min", "Bromelain digestion support"),
        ("Meal", "Smart Snack", "Roasted Edamame + Green Apple", "구운 에다마메 + 청사과", "18g", "220", "2 min", "Crunchy craving killer"),
        ("Meal", "Smart Snack", "Clear Whey Berry Isolate", "클리어 웨이 베리 아이솔레이트", "25g", "110", "1 min", "Easy protein top-up without dairy bloat"),
        # De-Bloat Drinks (10)
        ("Drink", "AM De-Bloat", "500ml Mineral Water + Fresh Lemon", "미네랄 워터 500ml + 생레몬", "0g", "10", "1 min", "Drink before first coffee"),
        ("Drink", "AM De-Bloat", "Unsweetened Roasted Corn Silk Tea", "무가당 옥수수수염차", "0g", "0", "3 min", "Classic Korean facial de-bloat staple"),
        ("Drink", "AM De-Bloat", "Hot Ginger & Mint Infusion", "생강 민트 허브티", "0g", "5", "4 min", "Calms gut bloating fast"),
        ("Drink", "AM De-Bloat", "Cucumber, Parsley & Lemon Infused Water", "오이 파슬리 레몬 워터", "0g", "15", "3 min", "Sip through morning deep work"),
        ("Drink", "Afternoon Glow", "Ceremonial Iced Matcha (Unsweetened)", "무가당 아이스 말차", "1g", "20", "3 min", "L-theanine calm + EGCG antioxidants"),
        ("Drink", "Afternoon Glow", "Hibiscus Iced Tea (Zero Sugar)", "무가당 히비스커스 아이스티", "0g", "5", "4 min", "Polyphenols + fluid balance"),
        ("Drink", "Afternoon Glow", "Coconut Water Splash + Sparkling Water", "코코넛 워터 스플래시 탄산수", "0g", "45", "1 min", "Natural potassium boost post-walk"),
        ("Drink", "PM Wind-Down", "Chamomile & Magnesium Glycinate Ritual", "캐모마일 티 + 취침 리추얼", "0g", "0", "3 min", "Deep sleep skin repair signal"),
        ("Drink", "PM Wind-Down", "Warm Rooibos Cinnamon Tea", "따뜻한 루이보스 시나몬티", "0g", "0", "3 min", "Curbs late-night sweet cravings"),
        ("Drink", "PM Wind-Down", "Warm Tart Cherry Sleep Spritz", "타트체리 슬립 워터 (소량)", "0g", "35", "2 min", "Natural evening wind-down"),
        # Face, Posture & Training Drills (14)
        ("Routine", "Face & Jawline", "60-Second Cool Water + Jaw Lymph Sweep", "60초 냉수 세안 + 턱선 림프 순환", "-", "-", "5 min", "Always downward toward collarbone"),
        ("Routine", "Face & Jawline", "Wall Chin-Tuck Cervical Reset (3x12)", "벽 턱 당기기 거북목 교정 (3x12)", "-", "-", "4 min", "Lengthens neck & sharpens submental line"),
        ("Routine", "Face & Jawline", "Suboccipital & Masseter Tension Release", "후두하근·저작근 턱 긴장 이완", "-", "-", "4 min", "Relieves clenched square-jaw tightness"),
        ("Routine", "Posture", "Wall Angels Thoracic Opener (3x10)", "월 엔젤 흉추·어깨 열기 (3x10)", "-", "-", "5 min", "Fixes rounded camera shoulders"),
        ("Routine", "Posture", "Doorway Chest Stretch (2x45s/side)", "문틀 가슴 근육 스트레칭", "-", "-", "3 min", "Counteracts laptop desk posture"),
        ("Routine", "Posture", "Dead Hang Shoulder Decompression (2x30s)", "철봉 매달리기 어깨 감압", "-", "-", "2 min", "Opens clavicles & posture line"),
        ("Routine", "Training", "Upper-Back & Shoulder Sculpt Circuit", "등 상부·어깨 라인 스컬프트 35분", "-", "-", "35 min", "Rows, lat pulldown, lateral raises, face pulls"),
        ("Routine", "Training", "Glute, Core & Leg Athletic Session", "하체·코어 애슬레틱 트레이닝 35분", "-", "-", "35 min", "RDL, split squats, planks, dead bugs"),
        ("Routine", "Training", "Post-Meal 15-Min Brisk Walk", "식후 15분 빠른 산책", "-", "-", "15 min", "Blunts glucose spike & speeds recomp"),
        ("Routine", "Skin Barrier", "AM 3-Step: Gentle Cleanse + Ceramide + SPF 50", "아침 3단계: 저자극 세안+세라마이드+SPF50", "-", "-", "3 min", "No skipped sunscreen days"),
        ("Routine", "Skin Barrier", "PM Double Cleanse + Barrier Seal", "저녁 이중세안 + 장벽 크림 실링", "-", "-", "4 min", "Remove SPF gently, never strip"),
        ("Routine", "Skin Barrier", "Fresh Pillowcase Twice Weekly", "주 2회 베개커버 교체", "-", "-", "2 min", "Stops unexplained cheek breakouts"),
        ("Routine", "Sleep", "10-Min Morning Sunlight Anchor", "기상 후 45분 내 10분 야외 자연광", "-", "-", "10 min", "Locks melatonin timing 15h later"),
        ("Routine", "Sleep", "45-Min Pre-Sleep Screen Sunset", "취침 45분 전 블루라이트 컷", "-", "-", "45 min", "Brighter eyes & deeper skin recovery"),
        # Style, Grooming & Visual Framing Upgrades (12)
        ("Style", "Visual Framing", "Precision Eyebrow Cleanup (Keep Density)", "눈썹 라인 정돈 (숱 유지)", "-", "-", "10 min", "Highest-ROI facial symmetry lever"),
        ("Style", "Visual Framing", "5-6 Week Haircut Silhouette Maintenance", "5~6주 주기 헤어 실루엣 정비", "-", "-", "45 min", "Clean nape & balanced side volume"),
        ("Style", "Color Harmony", "Near-Face Palette Audit (Top 5 Tops)", "얼굴 근처 상의 5벌 팔레트 점검", "-", "-", "15 min", "Retire washed-out colors near chin"),
        ("Style", "Wardrobe", "7-Piece Core Capsule Foundation", "7피스 핵심 캡슐 워드로브 구성", "-", "-", "30 min", "Eliminate morning outfit fatigue"),
        ("Style", "Wardrobe", "Sleeve & Trouser Hem Tailoring Pass", "소매·바지 기장 수선 점검", "-", "-", "20 min", "Makes $40 basics look $400"),
        ("Style", "Wardrobe", "Fabric Weight Upgrade (Heavy Cotton/Wool)", "탄탄한 원단(헤비코튼/울) 우선 선택", "-", "-", "10 min", "Creates cleaner shoulder & torso drape"),
        ("Style", "Detail", "Clean Footwear & Leather Care Check", "신발·가방 컨디션 주간 정비", "-", "-", "5 min", "Subconscious polish signal"),
        ("Style", "Detail", "Subtle Signature Scent (2 Sprays Max)", "은은한 시그니처 향 (2회 이하)", "-", "-", "1 min", "Clean skin/wood/citrus notes"),
        ("Style", "Detail", "Nightly Lip, Cuticle & Hair-End Seal", "취침 전 립·큐티클·헤어 끝 보습", "-", "-", "2 min", "Micro-details read as high-maintenance luxury"),
        ("Style", "Camera", "Daylight 30-45 Degree Window Setup", "자연광 30~45도 창가 촬영 세팅", "-", "-", "2 min", "Instant editorial skin finish"),
        ("Style", "Camera", "2x Portrait Focal Length Rule", "2배 망원 렌즈·눈높이 촬영 원칙", "-", "-", "1 min", "Eliminates wide-angle facial distortion"),
        ("Style", "Audit", "Biweekly Sunday Same-Light Check-In", "격주 일요일 동일 조명 체크인", "-", "-", "5 min", "Objective proof beats mirror guesswork"),
    ]
    assert len(rows) == 56, f"Expected 56 library rows, got {len(rows)}"
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Subcategory", "Title_EN", "Title_KO", "Protein", "Calories", "Time", "Glow_Benefit"])
        writer.writerows(rows)


def load_font(candidates, size):
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_editorial_images():
    serif_paths = [
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
    ]
    serif_bold_paths = [
        r"C:\Windows\Fonts\georgiab.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
    ]
    sans_paths = [
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]
    sans_bold_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]
    mono_paths = [
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\courbd.ttf",
    ]

    # 1. Cover 1280x720
    img = Image.new("RGB", (1280, 720), "#F6F1E9")
    d = ImageDraw.Draw(img)

    # Editorial frame
    d.rectangle([34, 34, 1246, 686], outline="#171512", width=3)
    d.rectangle([46, 46, 1234, 674], outline="#D6CCBC", width=1)

    # Right dark editorial dossier panel
    d.rectangle([760, 80, 1196, 640], fill="#171512")
    d.rectangle([776, 96, 1180, 624], outline="#3B352D", width=1)

    f_mono = load_font(mono_paths, 18)
    f_mono_sm = load_font(mono_paths, 15)
    f_h1 = load_font(serif_bold_paths, 64)
    f_h2 = load_font(serif_paths, 32)
    f_body = load_font(sans_paths, 22)
    f_bold = load_font(sans_bold_paths, 22)
    f_big = load_font(serif_bold_paths, 72)

    d.text((84, 88), "QUIETSTACK LABS  ·  EDITION 2027", fill="#A8452B", font=f_mono)
    d.text((84, 140), "GlowCode", fill="#171512", font=f_h1)
    d.text((84, 212), "2027 Playbook Kit", fill="#171512", font=f_h1)
    d.text((84, 304), "Visual Aura, Facial De-Bloat & 90-Day Recomp System", fill="#5C5449", font=f_body)

    # Swatch bar on left
    swatches = ["#1C1917", "#EAE3D5", "#8E6B4F", "#A8452B", "#B88B4A"]
    for i, hex_c in enumerate(swatches):
        x0 = 84 + i * 116
        d.rectangle([x0, 368, x0 + 102, 412], fill=hex_c, outline="#CFC5B6")

    bullets = [
        "18-Page Editorial Playbook PDF (8 Archetypes)",
        "5-Tab Auto-Formula Excel & Google Sheets Tracker",
        "56 EN/KO High-Protein Meals & De-Bloat Notion CSV",
        "1-Page Printable 14-Day Camera-Ready Reset Sheet",
    ]
    for i, b in enumerate(bullets):
        y = 446 + i * 42
        d.ellipse([86, y + 8, 96, y + 18], fill="#A8452B")
        d.text((112, y), b, fill="#171512", font=f_body)

    # Right dark card details
    d.text((806, 126), "WINTER ARC DOSSIER · GC-01", fill="#DFBA7C", font=f_mono_sm)
    d.text((806, 168), "Quiet Luxury", fill="#F6F1E9", font=f_h2)
    d.text((806, 206), "Sculptor", fill="#F6F1E9", font=f_h2)
    d.line([806, 260, 1148, 260], fill="#3B352D", width=1)
    d.text((806, 286), "GLOW READINESS", fill="#A69C8E", font=f_mono_sm)
    d.text((806, 314), "91 / 100", fill="#F6F1E9", font=f_big)
    d.text((806, 408), "FIRST VISIBLE SHIFT: DAY 10", fill="#DFBA7C", font=f_mono_sm)

    # Mini swatches inside dark card
    for i, hex_c in enumerate(["#1C1917", "#EAE3D5", "#8E6B4F"]):
        sx = 806 + i * 114
        d.rectangle([sx, 452, sx + 100, 512], fill=hex_c, outline="#6B6358")
        d.text((sx + 10, 522), hex_c, fill="#CFC6B9", font=f_mono_sm)

    d.rectangle([806, 566, 1148, 606], fill="#A8452B")
    d.text((846, 574), "INSTANT DIGITAL BUNDLE · $12", fill="#FFFFFF", font=f_mono_sm)

    img.save(IMAGES / "cover-1280x720.png")

    # 2. Thumbnail 600x600
    th = Image.new("RGB", (600, 600), "#171512")
    dt = ImageDraw.Draw(th)
    dt.rectangle([24, 24, 576, 576], outline="#DFBA7C", width=2)
    dt.rectangle([38, 38, 562, 562], outline="#3B352D", width=1)

    ft_mono = load_font(mono_paths, 16)
    ft_h1 = load_font(serif_bold_paths, 68)
    ft_sub = load_font(sans_paths, 22)

    dt.text((64, 72), "EDITION 2027 · WINTER ARC", fill="#DFBA7C", font=ft_mono)
    dt.text((64, 136), "Glow", fill="#F6F1E9", font=ft_h1)
    dt.text((64, 206), "Code", fill="#F6F1E9", font=ft_h1)
    dt.text((64, 276), "2027", fill="#A8452B", font=ft_h1)
    dt.text((64, 370), "90-Day Visual Aura,", fill="#CFC6B9", font=ft_sub)
    dt.text((64, 400), "De-Bloat & Recomp Kit", fill="#CFC6B9", font=ft_sub)

    for i, hex_c in enumerate(["#F6F1E9", "#C88A3B", "#A8452B", "#4F705B"]):
        sx = 64 + i * 116
        dt.rectangle([sx, 458, sx + 100, 496], fill=hex_c)

    dt.text((64, 524), "PDF · EXCEL · NOTION · 14-DAY SHEET", fill="#A69C8E", font=ft_mono)
    th.save(IMAGES / "thumbnail-600.png")


def build_zip_and_listing():
    readme_txt = RELEASE / "README_START_HERE.txt"
    readme_txt.write_text(
        """GLOWCODE 2027 — COMPLETE 90-DAY VISUAL AURA, DE-BLOAT & RECOMP KIT
=====================================================================

Thank you for picking up the GlowCode 2027 Playbook Kit!

Quick-Start Order (10 minutes):
1. Open GlowCode_2027_90Day_Playbook.pdf — Read Pages 1-6, then your Archetype Dossier (Pages 7-14).
2. Open GlowCode_2027_Tracker.xlsx (Excel or upload to Google Sheets) — Enter your baseline in Tab 01.
3. Import GlowCode_2027_Notion_Library.csv into Notion / Airtable / Sheets — Pick 2 weekday lunches & 2 AM drinks.
4. Print GlowCode_2027_14Day_Reset_CheatSheet.pdf — Tape it near your mirror or desk for Days 1-14.

Free Interactive Diagnostic & Shareable Cards:
https://quietstack-labs.github.io/glowcode-2027/

Support: alborotv@gmail.com
""",
        encoding="utf-8",
    )

    zip_path = RELEASE / "glowcode-2027-v1.0.zip"
    files = [
        RELEASE / "GlowCode_2027_90Day_Playbook.pdf",
        RELEASE / "GlowCode_2027_14Day_Reset_CheatSheet.pdf",
        RELEASE / "GlowCode_2027_Tracker.xlsx",
        RELEASE / "GlowCode_2027_Notion_Library.csv",
        readme_txt,
    ]
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, arcname=f.name)

    (RELEASE / "LISTING.md").write_text(
        """# Gumroad Listing Pack — GlowCode 2027 ($12)

- **Title:** GlowCode 2027 — 90-Day Visual Aura, Facial De-Bloat & Body Recomp Playbook Kit
- **URL Slug:** `glowcode-2027`
- **Checkout URL:** `https://playmaster72.gumroad.com/l/glowcode-2027` (40% off with `CYBER40` -> $7.20)
- **Price:** $12 USD
- **Upload ZIP:** `deliverables/glowcode-2027/release/glowcode-2027-v1.0.zip`
- **Cover Image:** `deliverables/glowcode-2027/images/cover-1280x720.png`
- **Thumbnail:** `deliverables/glowcode-2027/images/thumbnail-600.png`
- **Interactive Lead Magnet:** `https://quietstack-labs.github.io/glowcode-2027/`

## Description
Ready for a real 2027 Winter Arc transformation without crash diets or 10-step skincare clutter?

**GlowCode 2027** pairs your free 60-second Visual Aura diagnostic with a complete 90-day physical execution system designed to deliver visible facial de-bloat, cleaner posture, lean body recomp, and effortless wardrobe contrast.

### What You Get Immediately (Instant ZIP Download)
- **18-Page Editorial Playbook PDF:** Deep-dive dossiers for all 8 GlowCode Archetypes, 14-day facial & jawline de-bloat protocol, Mifflin-St Jeor body recomp math, 3-step glass-skin barrier routine, wardrobe contrast map, and camera-ready lighting rules.
- **5-Tab Auto-Formula Excel / Google Sheets Command Tracker (`GlowCode_2027_Tracker.xlsx`):** Auto-calculates your calories, protein, carbs, fats, hydration, 90-day habit streak %, skin/posture correlation, wardrobe ROI budget, and biweekly waist check-ins.
- **56-Item EN/KO Notion & Sheets Library (`GlowCode_2027_Notion_Library.csv`):** 20 high-protein glow meals, 10 de-bloat drinks, 14 posture/face/skin drills, and 12 grooming & camera upgrades.
- **1-Page Printable 14-Day Camera-Ready Reset Sheet (PDF):** Mirror/fridge checklist to lock in visible momentum in Weeks 1–2.

Try the free diagnostic & export your privacy-safe 9:16 story card first:
https://quietstack-labs.github.io/glowcode-2027/

## Tags
`glow up`, `winter arc`, `2027 planner`, `body recomp`, `skincare routine`, `notion template`, `excel tracker`, `self improvement`

## Viral Launch Copy (X / Threads)
I built a free 60-second **2027 GlowCode Decoder** that gives you:
- Your 1-of-8 Editorial Visual Aura Archetype
- Your 3-color wardrobe/lighting contrast palette
- Top 3 highest-ROI de-bloat, posture & recomp levers
- A privacy-safe 9:16 Story card (zero weight/age exposed)

Try it free (no login): https://quietstack-labs.github.io/glowcode-2027/
""",
        encoding="utf-8",
    )


def verify_all():
    # Verify PDFs exist and are non-empty
    playbook = RELEASE / "GlowCode_2027_90Day_Playbook.pdf"
    cheat = RELEASE / "GlowCode_2027_14Day_Reset_CheatSheet.pdf"
    assert playbook.stat().st_size > 12000, "Playbook PDF too small"
    assert cheat.stat().st_size > 3000, "CheatSheet PDF too small"

    # Count PDF pages cleanly via /Type /Page marker
    pb_bytes = playbook.read_bytes()
    page_count = pb_bytes.count(b"/Type /Page\n") + pb_bytes.count(b"/Type /Page\r") + pb_bytes.count(b"/Type /Page ")
    # Fallback regex check if reportlab formats differently
    import re
    pages = len(re.findall(rb"/Type\s*/Page\b", pb_bytes))
    assert pages == 18, f"Expected 18 pages in Playbook PDF, got {pages}"
    cheat_pages = len(re.findall(rb"/Type\s*/Page\b", cheat.read_bytes()))
    assert cheat_pages == 1, f"Expected 1 page in CheatSheet PDF, got {cheat_pages}"

    # Verify XLSX sheets & formulas
    wb = openpyxl.load_workbook(RELEASE / "GlowCode_2027_Tracker.xlsx", data_only=False)
    expected_sheets = [
        "01_Macro_Recomp_Calc",
        "02_90Day_Habit_Matrix",
        "03_Face_Skin_Posture_Log",
        "04_Wardrobe_Color_Audit",
        "05_Biweekly_Checkin",
    ]
    assert wb.sheetnames == expected_sheets, f"Unexpected sheets: {wb.sheetnames}"
    formula_count = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            for v in row:
                if isinstance(v, str) and v.startswith("="):
                    formula_count += 1
                    assert "#REF!" not in v and "#NAME?" not in v
    assert formula_count >= 100, f"Expected >=100 formulas, got {formula_count}"

    # Verify CSV
    with (RELEASE / "GlowCode_2027_Notion_Library.csv").open("r", encoding="utf-8-sig") as f:
        csv_rows = list(csv.reader(f))
    assert len(csv_rows) == 57, f"Expected 1 header + 56 rows, got {len(csv_rows)}"

    # Verify images
    im_cov = Image.open(IMAGES / "cover-1280x720.png")
    im_th = Image.open(IMAGES / "thumbnail-600.png")
    assert im_cov.size == (1280, 720), f"Cover size wrong: {im_cov.size}"
    assert im_th.size == (600, 600), f"Thumb size wrong: {im_th.size}"

    # Verify ZIP
    with zipfile.ZipFile(RELEASE / "glowcode-2027-v1.0.zip", "r") as zf:
        names = zf.namelist()
        assert len(names) == 5, f"Expected 5 files in zip, got {names}"
        assert zf.testzip() is None, "ZIP CRC check failed"

    print(
        f"BUNDLE_VERIFY_OK: playbook={pages}p, cheatsheet={cheat_pages}p, "
        f"xlsx_sheets={len(wb.sheetnames)}, formulas={formula_count}, "
        f"csv_items={len(csv_rows)-1}, zip_files={len(names)}, "
        f"cover={im_cov.size}, thumb={im_th.size}"
    )


if __name__ == "__main__":
    write_supporting_files()
    build_playbook_pdf(RELEASE / "GlowCode_2027_90Day_Playbook.pdf")
    build_cheatsheet_pdf(RELEASE / "GlowCode_2027_14Day_Reset_CheatSheet.pdf")
    build_tracker_xlsx(RELEASE / "GlowCode_2027_Tracker.xlsx")
    build_notion_csv(RELEASE / "GlowCode_2027_Notion_Library.csv")
    build_editorial_images()
    build_zip_and_listing()
    verify_all()
