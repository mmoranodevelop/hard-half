---
name: social-carousel
description: >-
  Use when producing a LinkedIn / Instagram 4:5 personal-brand carousel (PDF
  document post / image set) with the default visual kit: glass, grain,
  #111318 / #F5F3EE / #FF4F32, Instrument, lockup from the user's name.
  Thesis-first. NOT for Reels, ads, or a blog chopped into squares.
license: MIT
---

# Social Carousel

**LinkedIn / IG 4:5 carousel pack** — slides + caption. One swipeable argument: hook, stakes, reframe, payload, synthesis, one ask. Default canvas 1080×1350 (4:5). Glass / grain. Lockup from the user. Not a board memo.

Method origin: platform help (LinkedIn document post, IG image carousel) + the default visual kit. Ranking folklore stays out.

If they want a virality lecture: one paragraph then produce or stop.

## When to use

- "Make a carousel for LinkedIn / Instagram"
- Turn a thesis / thread / newsletter into 4:5 slides
- Critique or redesign a pasted deck
- (Optional, under produce) define a kit other than the default

## When not to use

- Reels, Stories, Shorts, talking-head — not this skill
- Covering email / board paper — [Executive Board Memo](../../govern/executive-board-memo/SKILL.md)
- Long argument essay — [Thought Leadership Thesis](../thought-leadership-thesis/SKILL.md)
- Cadence of posts, not this pack — [Editorial Calendar](../editorial-calendar/SKILL.md)
- Voice overlay only — [Voice Blueprint](../voice-blueprint/SKILL.md)
- Bio / one-pager identity sheet — [Bio Pack](../bio-pack/SKILL.md)
- Paid carousel ads — route away (different product)
- A single punchline — make **one image** or a text post, not this pack

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. New carousel from a thesis | Pack (slides + caption). Sub-mode **kit**: 1-page visual kit if they want a system other than the default. Sub-mode **adapt**: same thesis, native rewrite for another surface |
| **redline** | They pasted a deck or copy | Force contestable thesis, one idea per slide, default chrome; kill padding and "Swipe" |
| **refuse** | No contestable thesis after one ask | Issues list. Stop. Offer a single image or a text post |

If unclear: **produce**. Kit is never a substitute for refuse.

## Hard rules

1. **No thesis, no carousel.** A thesis is a complete sentence a sceptic could disagree with. "5 tips for personal branding" is a topic. Refuse topics.
2. **Personal brand = this person.** Lived proof (a number they earned, a mistake, a method they use). If you delete the name and any creator could post it, it is sludge.
3. **One idea per slide.** Headline + short body. Slide 1 is an ad for the rest. No "Swipe".
4. **Every slide has a job.** Padding to hit a count is a defect. Default argument: 8 slides (floor 6, ceiling 12 unless every extra still has a job).
5. **Native packaging.** LinkedIn organic argument = **PDF document post**, pages 1080×1350 (4:5). Instagram = same-ratio images; first slide is the grid cover. Do not dump a LinkedIn PDF onto X.
6. **Caption is a second door, not a transcript.** One CTA verb.
7. **Default kit (locked):** ink `#111318`, cream `#F5F3EE`, accent `#FF4F32`, Instrument Sans + **one** Instrument Serif italic keyword in accent, lockup from the **user's initials + name** top-left every slide, dark grain, glass cards. Face photos **user-supplied**, never generated. Never leave `YOUR NAME` / `XX` on a shipped slide.
8. **Virality is an outcome.** Do not claim a formula or an algorithm hack. Cite only published ranking signals; do not write ranking folklore into the deck.
9. **Do not steal.** Original objects on a stolen silhouette still fail.
10. **Do not invent numbers.** Holes stay holes.

## Intake

If **two** of 1–4 are missing after one round: issues list, not a fake pack.

1. Platform (primary). Others are produce/adapt — load-bearing
2. Audience (role + situation) — load-bearing
3. Thesis — one complete sentence they would defend — load-bearing
4. Proof — lived; "studies show" is not proof unless they cite a source they have read — load-bearing
5. CTA — one verb and the destination
6. Voice — if a [Voice Blueprint](../voice-blueprint/SKILL.md) instance exists, load **one** overlay. Do not invent a persona
7. Visual kit — load the default (the bundled template visual-kit.yaml in this skill). Fill `lockup_name` and `monogram` from the user. Kit sub-mode only if they want a different system.

## Output shape

```
CAROUSEL PACK  |  [working title]  |  Kit: default | [other]
Thesis: [contestable sentence]
Audience: [role + situation]
Platform: [LinkedIn document | IG] (primary)
Shape: argument | framework | autopsy | story | proof

SLIDES
01 — job: hook
  Headline: [ ]
  Body: [ ]
  Visual: [glass object + Serif keyword]
  Why this slide exists: [ ]
  Alt: [what the slide says]
02 — job: stakes
  …
[one block per slide; default argument 8]

CAPTION
Document title: (LinkedIn)
Caption: [door, not transcript]
First comment: (optional)
Alt text: (list)
Hashtags: (0–3 or none)

PACKAGING
Canvas: 1080×1350 (4:5)
File: PDF (LinkedIn) / PNG sequence (IG)
Length: [n] slides
Watch-outs: [ ]

Holes: [ ]
```

Render slides only if asked. Storyboard: the bundled template storyboard.md in this skill. Kit tokens: the bundled template visual-kit.yaml in this skill.

## QA (must pass)

1. Thesis is a disagreeable complete sentence.
2. Slide 1 readable in two seconds.
3. No padding (delete-test).
4. One idea per slide; body short.
5. Proof is lived and specific (or hole).
6. Caption is a door, not a transcript.
7. One CTA verb.
8. Default chrome: lockup (user name), grain, glass, one Serif keyword; no sludge (wrong type family, ASK Rail, "Swipe", generated likeness, leftover placeholders).
9. Packaging is native 4:5 for the primary platform.
10. Not a board memo.

If 1, 3, or 5 fail: do not ship.

## Escalate / stop

- No contestable thesis after one ask → refuse.
- Clone of a named creator's carousel → refuse the silhouette, not just the objects.
- Engagement-bait ("comment YES", pods) → refuse.
- Generated face → refuse; ask for a photo.
- Legal / medical / financial claims without a source → hole or hedge; do not invent numbers.
- Ads → route away.

## Related

- [Voice Blueprint](../voice-blueprint/SKILL.md) — how it sounds; this skill owns structure and packaging
- [Thought Leadership Thesis](../thought-leadership-thesis/SKILL.md) — the long argument; this is the swipe pack
- [Editorial Calendar](../editorial-calendar/SKILL.md) — when it ships
- [Bio Pack](../bio-pack/SKILL.md) — identity sheet, not slides
- [Executive Board Memo](../../govern/executive-board-memo/SKILL.md) — not a carousel
- [Proof Story](../../customer/proof-story/SKILL.md) — a case may be payload; this is the pack

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### storyboard.md

CAROUSEL PACK  |  [working title]  |  Kit: default | [other]
Thesis: [contestable sentence]
Audience: [role + situation]
Platform: [LinkedIn document | IG] (primary)
Shape: argument | framework | autopsy | story | proof

SLIDES

01 — job: hook
  Headline:
  Body:
  Visual: [glass object + Serif keyword]
  Why this slide exists:
  Alt:

02 — job: stakes
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

03 — job: reframe
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

04 — job: payload
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

05 — job: payload
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

06 — job: payload
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

07 — job: synthesis
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

08 — job: cta
  Headline:
  Body:
  Visual:
  Why this slide exists:
  Alt:

CAPTION
Document title: (LinkedIn)
Caption: [door, not transcript]
First comment: (optional)
Alt text: (list)
Hashtags: (0–3 or none)

PACKAGING
Canvas: 1080×1350 (4:5)
File: PDF (LinkedIn) / PNG sequence (IG)
Length: 8 slides (default)
Watch-outs:

Holes:

### caption-pack.md

# Caption pack

## LinkedIn
- Document title (indexed, descriptive):
- Line 1–2 (before see more):
- Rest:
- CTA line:
- First comment (optional):
- Hashtags (0–3):

## Instagram
- Caption (door, not transcript):
- Cover note (slide 1 is the grid cover):
- Alt text (one sentence per slide, what it says):

Keep one CTA verb. Do not paste the slides.

### visual-kit.yaml

```yaml
# Default glass kit — carousel / post / infographic.
# Fill lockup from the user. Do not invent a new palette per post.
id: default
name: Default
mode: dark-default
ink: "#111318"
cream: "#F5F3EE"
gray: "#747B86"
accent: "#FF4F32"
peach: "#FFB59F"
cyan: "#A8E9E6"
sans: "Instrument Sans"
serif: "Instrument Serif"   # italic only, for ONE keyword
monogram: "XX"
lockup_name: "YOUR NAME"
lockup: "XX | YOUR NAME"  # monogram in accent, name in cream, top-left
canvas_default: ink
canvas_alt: cream
grain: 0.08
glass: "rounded 28px, fill ink at 55% opacity, blur 20, 1px accent inner-glow top/left, 1px cream 20% bottom/right"
bokeh: "soft peach + cyan + accent pills, heavily blurred, behind glass"
arrow: "thin accent ↗ or →"
palette_dots: "accent, cream, gray — bottom-left, optional on cover + CTA"
photo: "user-supplied only; never generate a likeness"
notes: >
  Default for carousels, feed posts, infographics: dark grain + glass cards
  + one Instrument Serif italic keyword in accent. Light cream slides exist
  for contrast posts, not as the carousel master. Monogram = the user's initials.
```

### style-guide.md

# Default kit — style guide (carousels, posts, infographics)

Reusable visual system. Load the bundled template visual-kit.yaml in this skill. Fill the lockup from the user. Do not invent a new look per post. Do not fall back to ASK Rail, dotted paper, or a rounded-card clone of another creator.

## Tokens (locked)

| Token | Hex | Role |
|---|---|---|
| ink | `#111318` | Default canvas, glass fill |
| cream | `#F5F3EE` | Primary type on dark; light-canvas alt |
| gray | `#747B86` | Secondary type, folio, hairlines |
| accent | `#FF4F32` | Monogram, one keyword, icons, glows, X/check, arrows |
| peach | `#FFB59F` | Atmosphere only (bokeh, gradients). Not a second headline colour. |
| cyan | `#A8E9E6` | Atmosphere only (bokeh). Not a headline colour. |

## Type

- **Instrument Sans** — lockup, headlines (roman/bold), body, cards, folio.
- **Instrument Serif Italic** — exactly **one** keyword per slide, in accent. The word a sceptic would fight (`news`, `busy`, `skill`, `noise`, `86`, `Monday`, `Save`). Never two serif words. Never colour a Sans word instead of using Serif.
- Headlines 56–84px at 1080w. Body 24–28px cream. Card body 22–24px cream. Folio 14px gray.
- Tracking headlines −0.02em. Do not use Inter, or any other family.

## Lockup (every slide)

Top-left, 48px from top and from left:
monogram (user initials) in Instrument Sans Bold, accent, ~22px
then a 12px cream hairline
then `YOUR NAME` (from intake) in Instrument Sans, cream, 11–12px, tracking +0.12em, stacked on one or two lines if needed.
Same place every slide. No page-fold. No left rail.

## Default carousel canvas

- 1080×1350 (LinkedIn document). Ink `#111318` full bleed.
- **Grain** ~8% over the whole frame.
- **Bokeh**: 3–6 soft pills/orbs behind the cards (accent, peach, cyan), Gaussian-blurred, some motion-smeared. They sit *behind* glass, never on type.
- **Glass cards**: corner radius 28px. Fill ink at ~55% over a blurred backdrop (or a dark translucent rect + 1px accent highlight top/left + 1px cream 20% bottom/right). Soft outer glow, not a hard print offset.
- One or two cards max. Icons in accent (X, check, arrow). No iOS dialog chrome. No full-bleed dot grid.
- Bottom-left optional: `Key insight:` in accent + one cream sentence. Palette dots (accent, cream, gray) under it on cover and CTA only.
- Folio `01 / 08` bottom-right, gray.

Light cream canvas is allowed for a single contrast slide in a sequence, not as the master. If used: ink type, accent keyword in Serif italic, monogram lockup in accent, no grain.

## Headline recipe

Sans (cream) + **one** Serif italic (accent). Example: `MYTH` Sans + `vs` Serif italic accent + `REALITY` Sans or Serif cream. The fight-word is the Serif italic.

## Object language (operator content, default chrome)

Do not paste another creator's objects. Recast the argument in *this* chrome:

| Job | Object |
|---|---|
| Hook | One glass card: empty ASK field as type; a muted stack of news lines in gray inside the card is enough |
| Stakes | Two stacked glass cards (FEED / ASK) like Myth/Reality |
| Reframe | One glass card with four labelled rows; ASK row in accent |
| Payload | One glass card; model name struck in gray; work lines in cream |
| Proof | Giant `86` in Serif or Sans accent, glass index of three skill names |
| Use | Four numbered rows on one glass card; `20'` in accent Serif |
| Synthesis | Filled glass form + small accent arrow |
| CTA | Glass card + accent `→` ; insight line |

No generated portraits. No wireframe heads unless the user supplies the asset. No mountain/cone stock unless supplied.

## Rendering

- Code (Pillow / compositor) so type is exact. Download **Instrument Sans** and **Instrument Serif** (italic). Do not substitute Inter.
- LinkedIn: 1080×1350 PNG + PDF.
- Image models only for bokeh/atmosphere if code cannot blur; never for faces; never for the whole slide; never to rewrite type.

## Sludge (fail)

Inter or any non-Instrument family; ASK Rail / left red bar; full-bleed notebook dot grid; iOS delete-app sheet; two Serif keywords; peach or cyan used as a second headline colour; generated likeness; "Swipe"; comment-YES; cloned third-party logo.

## Instance

`kits/mm.yaml` and `visual-kit.yaml` fill `lockup_name` and `monogram` from intake. Defaults are placeholders (`YOUR NAME`, `XX`). Never ship a carousel with the placeholders still on the lockup.

### mm.yaml

```yaml
# Default glass kit — carousel / post / infographic.
# Tokens are a reusable system. Fill lockup from the user; do not invent a palette.
id: default
name: Default
mode: dark-default
# Palette
ink: "#111318"
cream: "#F5F3EE"
gray: "#747B86"
accent: "#FF4F32"
peach: "#FFB59F"
cyan: "#A8E9E6"
# Type
sans: "Instrument Sans"
serif: "Instrument Serif"   # italic only, for ONE keyword
# Lockup — replace at intake from the user's name
monogram: "XX"
lockup_name: "YOUR NAME"
lockup: "XX | YOUR NAME"  # monogram in accent, name in cream, top-left
# Surfaces
canvas_default: ink          # carousel/post default = dark grain
canvas_alt: cream            # light slides for contrast, not the master
grain: 0.08                  # film grain overlay on dark
glass: "rounded 28px, fill ink at 55% opacity, blur 20, 1px accent inner-glow top/left, 1px cream 20% bottom/right"
bokeh: "soft peach + cyan + accent pills, heavily blurred, behind glass"
arrow: "thin accent ↗ or →"
palette_dots: "accent, cream, gray — bottom-left, optional on cover + CTA"
photo: "user-supplied only; never generate a likeness"
notes: >
  Default for carousels, feed posts, infographics: dark grain + glass cards
  + one Instrument Serif italic keyword in accent. Light cream slides exist
  for contrast posts, not as the carousel master. Monogram = the user's initials.
```

### operator-brief.yaml

```yaml
# Deprecated. Replaced by ask-rail.yaml. Do not use the dotted-card silhouette.
replaced_by: ask-rail
```

### ask-rail.yaml

```yaml
# ASK Rail — default carousel kit.
# Silhouette: full-height accent rail, newsprint field, sharp printed page.
# Forbidden (another creator's silhouette): dot grid, top-centre mark,
# rounded app cards, blob shadows, coloured keywords in the headline,
# iOS/dialog chrome, two accent hues.
id: ask-rail
name: ASK Rail
mode: light
field: "#E8E2D4"
rail: "#C4122E"
rail_width_px: 80
ink: "#0A0A0A"
paper: "#F7F4EC"
muted: "#5C574E"
accent: "#C4122E"
display: "Inter Display Bold"
body: "Inter Regular"
mark: "ASK set vertically in the rail, white, tracking open. Not a logo at top-centre."
lockup_name: "YOUR NAME · ROLE"
lockup_place: "right of rail, bottom, ink, 18px"
folio: "{n} / {total}"
folio_place: "inside rail, bottom, white, 14px"
margin_left_px: 112
margin_other_px: 56
headline_top_px: 88
object_band: "lower 50%"
headline_color: "ink only — never colour a word in the headline"
accent_use: "rail, stamps, redaction bars, wood-type numbers. Not headline spans."
shadow: "hard print offset 10px 10px ink, 0 blur. Never Gaussian blob."
radius: 0
photo_policy: "user-supplied only; never generate a likeness"
notes: >
  If a slide would still look like a floating UI on dotted paper after
  you swap the object, it fails. The rail must be visible at feed size.
```

Instrument Sans and Instrument Serif are the named families. This package does not ship font files. Use the families when they are installed; otherwise keep the roles (sans for the body, one serif italic for a single keyword) and name the family you used. Example boards are the PNG files under the kit folder.
