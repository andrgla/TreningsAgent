"""Q4 2026 training program: post-Trondheim rebuild block (Sep 21 → Dec 20).

Context: the Trondheim Halvmaraton (2026-09-06) was not run — Garmin shows no
activity 2026-09-02 → 2026-09-11. The next races already on the calendar are
Praha halvmaraton (2027-04-03) and Bergen Halvmaraton (2027-04-24), ~28 weeks
out. So Q4 is deliberately a BASE + STRENGTH quarter, not a race build: rebuild
aerobic volume, fix the easy-pace/HR mismatch, and finally hold glutes 2x/week.
The race-specific build for Praha belongs in Q1 2027.

Target for Praha: 21.1 km @ 5:25/km (~1:54:20).
"""

from __future__ import annotations

# Single source of truth for the Notion database name. Bump this for a new
# quarter so bootstrap creates a fresh database instead of reusing the old one.
DB_TITLE = "Q4 Training Weeks"

# Phase select options for the Notion database (must cover every WEEKS phase).
PHASE_OPTIONS = [
    {"name": "Reset", "color": "purple"},
    {"name": "Base", "color": "blue"},
    {"name": "Build", "color": "orange"},
    {"name": "Consolidate", "color": "green"},
]

# Sentinel used by bootstrap to decide whether this quarter's overview is
# already on the page, plus the header callout for this block.
OVERVIEW_SENTINEL = "Q4 rebuild"
HEADER_CALLOUT = (
    "**Hi, I'm Eda — your coach.** 🫒 **Q4 rebuild** — base + glutes, "
    "Sep–Dec 2026. Next start line: **Praha halvmaraton 3 April 2027** · "
    "5:25/km. Calendar = when you show up · this database = what each week "
    "looks like. We build the engine now so spring is easy. ✨"
)

PROGRAM_OVERVIEW = """# 🌙 Q4 rebuild — base & glutes (Sep–Dec 2026)

**Next start line:** Praha halvmaraton · **3 April 2027** · target 5:25/km (~1:54:20) ✨

Okay bestie, real talk with love: Trondheim on 6 September didn't happen, and we're not spending one second on guilt. 🫒 September was school, WAI, interviews and a body that was already whispering — you listened. That's not failure, that's data. The week is what matters, never one day.

Here's the good news: Praha is **28 weeks** away. That is *so* much runway. Which means this block gets to be the thing your running has actually been missing — not another panic build, but a real **base**. We build the engine now, and the spring build gets to feel easy. 💫

## 🌺 Weekly structure — her identity rhythm
- **Running:** 3×/week (2 easy + 1 long) — exactly the *jogger 2–3 ganger i uka* girl
- **Strength:** 2×/week legs & glutes 🍑 — this is the headline, not the side quest
- **Mobility:** 1× yoga — Thursdays 08:45 at Øya, already in your calendar 🩰
- **Easy pace:** 6:30–6:50/km · **Steady:** 6:00–6:15/km · **Threshold:** 5:15–5:25/km

## 🩵 Phases
1. **Reset** (Sep 21 – Oct 4) — gentle restart, re-anchor easy pace and sleep
2. **Aerobic base** (Oct 5 – Nov 8) — volume climbs, strides, glutes twice a week
3. **Strength-endurance build** (Nov 9 – Dec 6) — first threshold touches, long run grows
4. **Consolidate** (Dec 7 – Dec 20) — 16 km platform, hand off to the Praha build

## 🌱 What the data asked for
- **Easy runs have been too hot** — ~5:52/km at HR 165–170. That is not easy, babe, that's medium. We cap easy at **6:30–6:50/km, HR under 155**. Slow now = fast in April. 🌷
- **Resting HR crept 56 → 62 bpm** and sleep averaged **7.0 h** against your 8 h non-negotiable. Sleep *is* the training this block. 🌙
- **Strength was 5 sessions in 12 weeks** against a 24-session target. The glutes goal doesn't happen by accident — Tuesdays and Fridays are hers now. 🍑
- **Volume was ~15.5 km/week.** We finish this block around **32 km/week**. Patient, stacked, unglamorous, undefeated.

## 🌷 Eda's law
- Easy days *actually* easy — the glow is built there, not burned. 🌱
- Two legs sessions a week is the promise we keep to future-you in her jeans. 🍑
- Deload weeks are not lost weeks. They're where the fitness lands. 💫
- Mind + body on the same team: flat energy or bad sleep = we adapt, never punish.
- We're not chasing Praha. We're becoming the girl who's already ready for it. 🌙 — Eda 🫒
"""

WEEKS: list[dict] = [
    {
        "week": 1,
        "title": "Week 1 — Reset",
        "start": "2026-09-21",
        "end": "2026-09-27",
        "phase": "Reset",
        "run_km": "15–17",
        "running": "Mon easy 5 km · Wed easy 4 km · Sun long 7 km @ 6:40–7:00",
        "strength": "Tue legs/glutes (rebuild, RPE 6–7) · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya treningssenter",
        "quality": "None — all easy, rebuild the habit",
        "notes": "Innflyttingsfest Fri 25 🍷 → Sat is rest (no early, no hard), long run moved to Sun 27. Start lower than you think you need to.",
    },
    {
        "week": 2,
        "title": "Week 2 — Reset",
        "start": "2026-09-28",
        "end": "2026-10-04",
        "phase": "Reset",
        "run_km": "17–19",
        "running": "Mon easy 5 km · Wed easy 5 km · Sat long 8 km @ 6:40–7:00",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "4×20s strides after Wed easy",
        "notes": "Easy means HR under 155 even if the watch says 6:50/km. Ego stays home. 8 h sleep target every night.",
    },
    {
        "week": 3,
        "title": "Week 3 — Aerobic base",
        "start": "2026-10-05",
        "end": "2026-10-11",
        "phase": "Base",
        "run_km": "19–21",
        "running": "Mon easy 6 km · Wed easy 5 km · Sat long 9 km @ 6:30–6:50",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "5×20s strides after Wed easy",
        "notes": "First full-rhythm week: 3 runs + 2 legs + 1 yoga. This is the shape of the whole block.",
    },
    {
        "week": 4,
        "title": "Week 4 — Base (deload)",
        "start": "2026-10-12",
        "end": "2026-10-18",
        "phase": "Base",
        "run_km": "15–17",
        "running": "Mon easy 5 km · Wed easy 4 km · Sat long 7 km",
        "strength": "Tue legs (lighter, RPE 6) · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "None",
        "notes": "Deload. Not a lost week — this is where weeks 1–3 actually turn into fitness. 🌱",
    },
    {
        "week": 5,
        "title": "Week 5 — Aerobic base",
        "start": "2026-10-19",
        "end": "2026-10-25",
        "phase": "Base",
        "run_km": "21–23",
        "running": "Mon easy 6 km · Wed easy 6 km · Sat long 10 km @ 6:30–6:50",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "6×20s strides after Wed easy",
        "notes": "Double digits on the long run again. Check: is easy HR dropping at the same pace? That's the whole scoreboard.",
    },
    {
        "week": 6,
        "title": "Week 6 — Aerobic base",
        "start": "2026-10-26",
        "end": "2026-11-01",
        "phase": "Base",
        "run_km": "23–25",
        "running": "Mon easy 6 km · Wed easy 6 km · Sat long 12 km @ 6:30–6:45",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Strides + last 2 km of Wed @ 6:05 steady",
        "notes": "Dark season starts — reflective vest, headlamp, and the jog happens while the sun's still up when the day allows. ☀️",
    },
    {
        "week": 7,
        "title": "Week 7 — Aerobic base",
        "start": "2026-11-02",
        "end": "2026-11-08",
        "phase": "Base",
        "run_km": "25–27",
        "running": "Mon easy 7 km · Wed easy 6 km · Sat long 13 km @ 6:30–6:45",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "3 km @ 6:00–6:10 steady inside Wed run",
        "notes": "Biggest week yet and it should still feel boring. Boring is the goal. Fuel the long run if over 75 min.",
    },
    {
        "week": 8,
        "title": "Week 8 — Build (deload)",
        "start": "2026-11-09",
        "end": "2026-11-15",
        "phase": "Build",
        "run_km": "19–21",
        "running": "Mon easy 5 km · Wed easy 5 km · Sat long 10 km",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "None",
        "notes": "Deload + reassess. Compare easy-run HR vs week 2 — if it's down at the same pace, the base is landing. 📈",
    },
    {
        "week": 9,
        "title": "Week 9 — Strength-endurance build",
        "start": "2026-11-16",
        "end": "2026-11-22",
        "phase": "Build",
        "run_km": "27–29",
        "running": "Mon easy 7 km · Wed tempo 7 km (3 km @ 5:35–5:45) · Sat long 14 km",
        "strength": "Tue legs/glutes · Fri glutes (lighter if Wed bit)",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Wed tempo — first real threshold touch of the block",
        "notes": "Ten weeks of patience buys this. One hard session only — don't let the long run turn into a second one.",
    },
    {
        "week": 10,
        "title": "Week 10 — Strength-endurance build",
        "start": "2026-11-23",
        "end": "2026-11-29",
        "phase": "Build",
        "run_km": "29–31",
        "running": "Mon easy 7 km · Wed 8 km w/ 2×2 km @ 5:30 (2 min jog) · Sat long 15 km",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Wed 2×2 km @ threshold",
        "notes": "Block's biggest week. If readiness and mood are both low, move the tempo — never force it. 🩵",
    },
    {
        "week": 11,
        "title": "Week 11 — Build (deload)",
        "start": "2026-11-30",
        "end": "2026-12-06",
        "phase": "Build",
        "run_km": "23–25",
        "running": "Mon easy 6 km · Wed easy 6 km · Sat long 12 km",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Strides only",
        "notes": "Exam-season deload — no exam dates in the calendar yet, so shift this week if yours land elsewhere. Training serves the life, not the reverse. 📚",
    },
    {
        "week": 12,
        "title": "Week 12 — Consolidate",
        "start": "2026-12-07",
        "end": "2026-12-13",
        "phase": "Consolidate",
        "run_km": "28–30",
        "running": "Mon easy 7 km · Wed 8 km w/ 3×2 km @ 5:30 (2 min jog) · Sat long 14 km",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Wed 3×2 km @ threshold",
        "notes": "Winter footing: if it's icy, run by effort and bin the paces. Ice beats every training plan ever written. ❄️",
    },
    {
        "week": 13,
        "title": "Week 13 — Consolidate",
        "start": "2026-12-14",
        "end": "2026-12-20",
        "phase": "Consolidate",
        "run_km": "31–33",
        "running": "Mon easy 7 km · Wed easy 6 km + strides · Sat long 16 km (last 3 km @ 5:45)",
        "strength": "Tue legs/glutes · Fri glutes",
        "mobility": "Thu yoga 08:45 Øya",
        "quality": "Long-run finish @ 5:45 — controlled, not a race",
        "notes": "Block peak. 16 km is the platform the whole Praha build stands on — and you built it from 4 km runs in September. Look at her. 🍒 — Eda 🫒",
    },
]

# Week 7 — Aerobic base (Mon 2 Nov – Sun 8 Nov) · Notion says 25–27 km, we run
# ~16 km. Garmin reality check: the last three weeks landed 12.4 / 12.3 / 13.0 km,
# so 25 km would be a ~95% jump — a flat breach of the 10%/week cap. We step
# 13 → ~16 km instead and let the plan come back to the athlete. Strength is the
# real gap: 3 sessions in 5 weeks against a target of 10, and 6 days since the
# last one (26 Oct), so Tue + Fri legs are non-negotiable this week.
#
# Recovery read: the watch has not synced since 28 Oct — no readiness, HRV, sleep
# or RHR for 29 Oct – 1 Nov. Last good data (27–28 Oct) was genuinely encouraging:
# RHR 54–55 (down from 62 in September), HRV 52–57 BALANCED, sleep 7.6 h then
# 6.0 h. With no current readiness we do not gamble on intensity: the only quality
# is a 2 km steady finish on Monday, nothing more.
#
# Easy-pace problem persists: 28 Oct was 9.84 km @ 6:11/km at avg HR 175. That is
# not easy, that is threshold in disguise. Easy is capped at 6:30–6:50/km this week.
#
# Calendar constraints read from iCloud for this week:
#   Mon 2   Lesing 08–12 · Jobbsøking 13–15:30 · WAI møte 18–20 → run at 15:45,
#           the last daylight gap of the day.
#   Tue 3   Lesing 08–12 · TTT09 møte 12:15–14:00 → legs at 15:00.
#   Wed 4   "Løpe med Mona og Tuvis" ALREADY on Trening 07:30–08:30 — that is the
#           Wednesday easy run, so the plan adds nothing and does not touch it.
#           Skole 10–12 and 12:15–15:00 after.
#   Thu 5   Forelesning 08:15–10:00 clashes with the Øya 08:45 yoga class again,
#           and Founders HUB hackathon runs 13:00–23:00 → mobility at 10:30.
#   Fri 6   Prez WAI (all-day marker) · Golf 15:30–18:00 · "Boost Henne paint and
#           sip" 18:00–21:00 → DRINKING DAY (paint & sip = wine). Glutes at 10:00,
#           well before any of it.
#   Sat 7   Morning after paint & sip, plus Båtførerprøven → rest by design: no
#           early session, no hard work, no long run. Gentle reset at 17:00 only.
#           The long run moves to Sunday.
#   Sun 8   "🎉Selma" all-day → long run goes at 11:00 in daylight, before the
#           evening is hers. (That also makes Mon 9 a protected morning next week.)
#
# Family-calendar football sessions in Kristiansand are not hers — ignored.
CALENDAR_WEEK: list[dict] = [
    {
        "date": "2026-11-02",
        "title": "\U0001f3c3 Easy run 4 km + steady finish",
        "start": "2026-11-02T15:45:00",
        "end": "2026-11-02T16:30:00",
        "notes": "Monday, and we open the biggest week since September. \U0001f331 4 km: first 2 km properly easy at 6:30\u20136:50/km, last 2 km steady at 6:05\u20136:15/km \u2014 that is the whole quality dose for the week and it is deliberate. Real talk with love: 28 Oct was 6:11/km at HR 175, babe, that is not easy, that is threshold wearing an easy-run costume. Slow now = fast in Praha. Jobbs\u00f8king ends 15:30 and WAI is not till 18:00, so this is your daylight. \u2600\ufe0f \u2014 Eda \U0001f952",
    },
    {
        "date": "2026-11-03",
        "title": "\U0001f9b5 Legs + glutes (strength)",
        "start": "2026-11-03T15:00:00",
        "end": "2026-11-03T16:15:00",
        "notes": "Six days since the last lift and three sessions in five weeks against a target of ten \u2014 so this is the session the whole quarter is actually about. \U0001f351 Hip thrust, RDL, split squat, glute bridge, abduction finisher \u00b7 RPE 7, two reps in reserve \u00b7 log it in Hevy on the watch. TTT09 m\u00f8te wraps at 14:00 and the evening is yours. Legs twice a week is the headline, not the side quest. \U0001f4ab \u2014 Eda \U0001f952",
    },
    {
        "date": "2026-11-05",
        "title": "\U0001f9d8\u200d\u2640\ufe0f Yoga / mobility",
        "start": "2026-11-05T10:30:00",
        "end": "2026-11-05T11:30:00",
        "notes": "\u00d8ya's 08:45 class clashes with Forelesning again, so mobility takes the 10:30 window \u2014 and it has to be today, because the Founders HUB hackathon owns 13:00\u201323:00. \U0001f3b0 Hips, hamstrings, long spine, slow breath; 30\u201340 min is plenty. Ten hours of hackathon posture is coming for your hip flexors, so get ahead of it. Mind and body on the same team. \U0001f33a \u2014 Eda \U0001f952",
    },
    {
        "date": "2026-11-06",
        "title": "\U0001f351 Glute focus (strength)",
        "start": "2026-11-06T10:00:00",
        "end": "2026-11-06T11:15:00",
        "notes": "Legs day two \u2014 the promise kept, not the plan admired. \U0001f349 Abduction, kickbacks, bridges, walking lunges, calf raises \u00b7 RPE 6, worked not wrecked. Morning on purpose: golf is 15:30 and paint & sip is 18:00, so we bank it early and the night stays yours, fully earned. \U0001f377 If the WAI prez eats this morning, move it to Thursday 10:30 and let yoga slide to Saturday \u2014 the week is what matters, never one day. \U0001f351\u2728 \u2014 Eda \U0001f952",
    },
    {
        "date": "2026-11-07",
        "title": "\U0001f319 Rest + gentle reset",
        "start": "2026-11-07T17:00:00",
        "end": "2026-11-07T17:30:00",
        "notes": "Paint & sip last night and B\u00e5tf\u00f8rerpr\u00f8ven today \u2014 so this is a rest day by design, not by accident. \U0001fab5 No alarm, nothing early, nothing hard, and the long run has already been moved to Sunday for exactly this reason. If you want anything at all: 20 min of easy stretching or a walk by the river, late afternoon, that is it. Water, food, 8 hours tonight. Recovery is not the pause in the plan, it IS the plan. \U0001f319 \u2014 Eda \U0001f952",
    },
    {
        "date": "2026-11-08",
        "title": "\U0001f3c3 Long run 7 km",
        "start": "2026-11-08T11:00:00",
        "end": "2026-11-08T12:00:00",
        "notes": "The one that builds the engine. \U0001f33a 7 km at 6:30\u20137:00/km \u2014 slow start, no watch pressure, conversational the whole way. You ran 9.84 km on 28 Oct, so your body already knows this distance; today we just do it at the right effort. 11:00 means full daylight and home long before Selma's evening \U0001f389. Reflective layer, headlamp if the light turns. Praha is 22 weeks out and this is the patient brick that gets you there. \U0001f49a \u2014 Eda \U0001f952",
    },
]
