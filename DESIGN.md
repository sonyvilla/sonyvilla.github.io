---
name: Sony Villa Ambika 2
description: A private pool villa in Bazargaon, Nagpur, dressed for the night of your party.
colors:
  night: "#16193A"
  night-2: "#1E2250"
  wire: "#3B3F66"
  bulb: "#FFC45C"
  bulb-dim: "#6B5A3C"
  marigold: "#F08A1C"
  marigold-2: "#F6A532"
  leaf: "#3E8E4A"
  cream: "#F6EFE3"
  mist: "#CFCBE6"
  frame: "#0F3440"
  frame-ink: "#BFE9E8"
  frame-rule: "#5FC3C2"
typography:
  display:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(64px, 19vw, 150px)"
    fontWeight: 400
    lineHeight: 0.9
    letterSpacing: "-0.005em"
  display-devanagari:
    fontFamily: "Kalam, Yatra One, serif"
    fontSize: "clamp(60px, 17.5vw, 140px)"
    fontWeight: 700
    lineHeight: 1.12
  subdisplay:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(30px, 8.6vw, 60px)"
    fontWeight: 400
    lineHeight: 1.05
  headline:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(38px, 10vw, 64px)"
    fontWeight: 400
    lineHeight: 1.05
  title:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(28px, 7.4vw, 40px)"
    fontWeight: 400
    lineHeight: 1.12
  body:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 500
    lineHeight: 1.55
  action:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 800
    lineHeight: 1
  label:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 700
    lineHeight: 1
  label-small:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1.25
rounded:
  pill: "999px"
  frame: "6px"
  focus: "4px"
spacing:
  gutter: "20px"
  gutter-wide: "64px"
  section: "56px"
  section-wide: "96px"
  column: "1040px"
components:
  button-primary:
    backgroundColor: "{colors.marigold}"
    textColor: "{colors.night}"
    typography: "{typography.action}"
    rounded: "{rounded.pill}"
    padding: "0 28px"
    height: "60px"
  button-primary-hover:
    backgroundColor: "{colors.marigold-2}"
    textColor: "{colors.night}"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.cream}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "52px"
  button-outline-hover:
    backgroundColor: "{colors.marigold}"
    textColor: "{colors.night}"
  button-quiet:
    backgroundColor: "transparent"
    textColor: "{colors.mist}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "52px"
  lang-pill:
    backgroundColor: "transparent"
    textColor: "{colors.mist}"
    rounded: "{rounded.pill}"
    padding: "0 10px"
    height: "36px"
  lang-pill-current:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.night}"
  photo-frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
  map-label-home:
    backgroundColor: "{colors.bulb}"
    textColor: "{colors.night}"
    typography: "{typography.label-small}"
    rounded: "{rounded.pill}"
    padding: "3px 8px"
---

# Design System: Sony Villa Ambika 2

## Overview

**Creative North Star: "Jhalar Night"**

The site is the villa on the night of a party. A string of bulbs swags across the top of the page and across each section seam, marigold garland strands hang at the edges of the first screen, and everything sits on a deep night indigo. Lettering is warm cream in a festive Indian display face; reading text is a plain, sturdy Devanagari-capable sans. The decoration is drawn from things a host actually hangs up (bulb strings, marigold strings, a leaf), never from abstract ornament.

Density is low and phone-first: one column, large type, one dominant marigold action per screen, generous section padding. On wide screens the first view centers on a single column and lower sections hold a 1040px measure with alternating two-column rows. Motion is rare and literal: the lights switch on once, and the route car drives once. Everything else only changes color on hover.

The world rejects the farmhouse-listing default of a full-bleed pool photo under white type with a row of amenity chips. It has no glows and no gradients; light is shown as flat yellow dots, not as bloom.

**Key Characteristics:**
- Night indigo ground with alternating deeper bands; cream and mist text.
- Bulb yellow only for things that are light; marigold only for booking and garlands.
- Yatra One for Latin display, Kalam 700 for Devanagari display, Mukta for all text.
- Pill-shaped controls, 6px photo frames on neutral drop shadows.
- Bulb-dot list markers, dotted wire connectors, bulb-string section dividers.
- Two motions in total: lights on at load, the car on the route map.

## Colors

A night palette: one cold dark ground, two warm festival colors with strictly separated jobs, and a teal reserved for photo frames.

### Primary
- **Marigold** (marigold): the booking action. Fills every WhatsApp pill and the phone dock, outlines the directions button, underlines contact links, draws the route on the map, and colors the garland flowers. It is the only filled action color on the site.
- **Light Marigold** (marigold-2): hover state of the marigold pills, the second flower on each garland, the "Ambika 2" subtitle, and icon strokes inside outlined actions.

### Secondary
- **Bulb Yellow** (bulb): light and only light. Lit bulbs on the string, bulb-dot list markers, turn bulbs on the map, the villa pin's center, the "home" map label, text selection, and the focus ring.
- **Unlit Bulb** (bulb-dim): the off state of any bulb before it lights (string bulbs before load, turn bulbs and step markers before the car passes).

### Tertiary
- **Leaf Green** (leaf): the single leaf at the foot of each garland strand. Nothing else.
- **Pool Teal Frame** (frame), **Frame Ink** (frame-ink), **Frame Rule** (frame-rule): the inside of photo frames. Frame is the ground a photo sits on; ink and rule mark a frame whose photo has not arrived yet.

### Neutral
- **Night Indigo** (night): page ground, html background, theme color, footer, and the ink on every light-filled surface (pill text, current language pill text, map home label).
- **Deep Night Band** (night-2): background of alternating sections (every odd section in main), so the page reads as bands of night.
- **Wire** (wire): the bulb-string wire, garland threads, dotted step connectors, the footer top rule, and the quiet button's outline.
- **Cream** (cream): display lettering, headings, active link text, the current language pill, the skip link, and the car body on the map.
- **Mist** (mist): body copy, secondary text, inactive language links, and map labels.

### Named Rules
**The Light Is Bulb Rule.** Bulb yellow means something is lit. It never fills a button, never colors body text, never decorates a frame. If it is not a bulb, a bullet bulb, a turn bulb, the villa pin, selection or focus, it is not bulb yellow.

**The One Marigold Action Rule.** Marigold is the booking path. A filled marigold pill always means "message the owner"; the same fill is never used for a secondary action.

**The Teal Stays In The Frame Rule.** Pool teal appears only inside photo frames. It is never used for text, controls or section grounds.

## Typography

**Display Font:** Yatra One (Latin only), falling back to Kalam for Devanagari
**Devanagari Display Font:** Kalam 700
**Body Font:** Mukta (500, 700, 800), with system-ui fallback

**Character:** Yatra One is a hand-cut Indian festival signboard face, warm and celebratory against the night; Mukta is a calm, legible Devanagari-and-Latin sans that keeps the practical text easy to read outdoors on a phone.

All fonts are self-hosted as woff2 and split by `unicode-range` into Latin and Devanagari files. Yatra One ships a Latin subset only, because it cannot form Devanagari conjuncts correctly; Devanagari display text falls through to Kalam 700. On Hindi and Marathi pages the villa name sets Kalam first, so its digits ("2") match the surrounding Devanagari letterforms (Kalam ships a digits-only Latin file for this). Under `:lang(hi)` and `:lang(mr)`, headings switch to weight 700 with `font-synthesis: none`, body line height opens to 1.7, and heading line heights open (h2 to 1.25) to clear matras.

### Hierarchy
- **Display** (Yatra One 400, clamp(64px, 19vw, 150px), 0.9, tracking -0.005em): the villa name only, in cream. Devanagari pages use Kalam 700 at clamp(60px, 17.5vw, 140px), line height 1.12.
- **Subdisplay** (Yatra One 400, clamp(30px, 8.6vw, 60px), 1.05): the "Ambika 2" line under the name, in light marigold.
- **Headline** (Yatra One 400, clamp(38px, 10vw, 64px), 1.05): section headings, cream.
- **Title** (Yatra One 400, clamp(28px, 7.4vw, 40px), 1.12): the three use headings.
- **Body** (Mukta 500, 18px; 19px from 900px, 1.55): all reading text, mostly mist. Measures held at 34ch (hero line, 46ch on desktop), 40ch (use text) and 44ch (steps).
- **Action** (Mukta 800, 20px, 1): text inside marigold booking pills.
- **Label** (Mukta 700, 15 to 17px, 1): language switch (15px), outlined and quiet buttons and the Instagram link (17px), footer name uses display at 24px.
- **Label Small** (Mukta 700, 13 to 14px, 1.25): map labels. Map credit uses Mukta 500 at 11px.

### Named Rules
**The Conjunct Rule.** Never set Devanagari in Yatra One. Any display text that can contain Devanagari resolves to Kalam 700 at weight 700 with synthesis off.

**The Display Is Lettering Rule.** Yatra One and Kalam are for the name, section headings and use titles. Buttons, labels, lists and body copy are always Mukta.

## Layout

Phone-first single column with a 20px gutter. Sections pad 56px top and 8px bottom (the last one 56px bottom); alternating sections take the deeper night band, so each seam is a color change rather than a rule. A bulb string band (86px tall, full viewport width) crosses the top of the How and footer areas as the section divider.

From 900px the gutter becomes 64px, body steps to 19px, and section content holds a 1040px column (`padding-inline: max(gutter, (100% - 1040px) / 2)`), with 96px section padding. The first view centers: name, line and the 420px-wide booking pill stacked above a 21:9 photo at column width. Use rows become two-column (1.3fr / 1fr, alternating sides, 48px gap); How splits heading-and-button left, steps right (1fr / 1.2fr, 64px gap); Where splits map and route text (1.15fr / 1fr, 56px gap); the gallery goes from two columns (lead image full width at 16:9) to four columns (lead image 2x2), 8px gaps on phone and 12px on desktop. The footer becomes text left, language switch right.

On phones a fixed marigold booking dock (12px from the edges, above the safe area) slides up once the page's own booking buttons have scrolled out of view; it is hidden from 900px.

## Elevation & Depth

Depth comes from tonal bands of night and a single neutral drop shadow under objects that sit on the page (photo frames, the map, the phone dock). Shadows are pure black at low opacity with a negative spread, so they read as weight, never as glow. Nothing is lit with colored shadows, blur halos or gradients.

### Shadow Vocabulary
- **Frame Drop** (`box-shadow: 0 14px 30px -14px rgba(0, 0, 0, .55)`): photo frames and the map.
- **Dock Lift** (`box-shadow: 0 10px 28px -8px rgba(0, 0, 0, .6)`): the fixed phone booking dock only.

### Named Rules
**The No Glow Rule.** Light is a flat yellow dot. No glows, no gradients, no colored shadows; every shadow is neutral black.

## Shapes

Two shapes dominate: the full pill (999px) for every interactive control (booking pills, outlined and quiet buttons, language links, skip link, map labels), and the circle for every light (bulbs, bullet bulbs, turn bulbs, villa pin). Photo frames and the map use gently rounded corners (6px). Focus rings carry a 4px radius; the map credit 4px. Dividers are drawn, not ruled: a swagged wire with hanging bulbs, and dotted 2px wire lines connecting step bulbs. Icons are inline SVG line or fill drawings sized 20 to 24px.

## Components

### Buttons
Round, warm and unmistakable; the booking pill is the loudest object on any screen.
- **Shape:** full pill (999px).
- **Primary (booking):** marigold fill, night text, Mukta 800 20px, 60px tall, 28px side padding, 12px gap to a 24px WhatsApp glyph. Full width on phones in the hero, capped at 420px elsewhere.
- **Hover / Active:** fill shifts to light marigold over 0.2s; active nudges down 1px. Focus shows the global 3px bulb-yellow outline at 4px offset.
- **Outline (directions):** 2px marigold border, cream text, 52px tall; the icon stroke is light marigold. Hover fills marigold with night text and icon.
- **Quiet (replay):** 1.5px wire border, mist text, 52px tall. Hover turns text cream and border mist.

### Language Switch
- **Style:** a row of Mukta 700 15px pills, 36px tall, mist text. The current language is a cream pill with night text. Hover brings text to cream. Sits under the bulb string at top right on phones, and in the footer.

### Links
- **Style:** contact links are cream, bold, with a 1.5px marigold underline at 0.24em offset; hover turns the underline bulb yellow. The Instagram link reveals its marigold underline only on hover, with a light marigold icon.

### Photo Frame
- **Corner Style:** 6px, overflow clipped.
- **Background:** pool teal frame behind the image.
- **Shadow Strategy:** Frame Drop.
- **Ratios:** 4:3 in the hero and uses on phones, 21:9 for the desktop hero, 1:1 and 16:9 in the gallery.
- **Pending state:** while the owner's photos are outstanding, a frame without a photo shows a dashed frame-rule box with frame-ink text naming what will go there. This is a placeholder, not a pattern (see Do's and Don'ts).

### Bulb String (signature)
An 86px band: a wire swagged in 200px spans with seven 4.6px-radius bulbs per span, each on a short cap. It renders as a repeating CSS background without JS and is redrawn as inline SVG with JS. In the header the bulbs start unlit and switch on left to right over about 1.2s on load (0.9s fill transition each, staggered); with reduced motion they start lit. As a band it crosses section seams and the footer top.

### Garland Strands (signature)
Two vertical strings at the hero's edges: alternating marigold and light marigold flowers on a wire thread ending in one leaf-green leaf. 16 by 92px on phones, 28 by 262px from 900px. Header only.

### Bulb Lists
Ordered steps and route steps use a 12px bulb-yellow dot in place of numbers; booking steps join consecutive dots with a 2px dotted wire line. Use headings carry the same dot in a 14px marker column.

### Route Map (signature)
A drawn map on a darker night ground (#121538): minor roads #2B3065 at 3px, main roads #464C8B at 7px, trunk roads #61679F at 11px, round caps. The route is marigold at 30% opacity, overdrawn at full marigold as the car (cream body, night glass, bulb lamp) drives it. Turn bulbs (14px, 2px night ring) and their step markers go from unlit to bulb as the car passes; the villa pin is a 22px bulb dot with a 4px marigold ring. Labels are pills of night at 88% opacity with mist text; places use cream, and "home" is a bulb pill with night text. Credit sits bottom right. Reduced motion and no-JS show the full route lit.

### Phone Dock
A fixed booking pill with the primary button style plus Dock Lift. It slides up from below (0.4s) once the in-page booking buttons leave view. Phone widths only.

## Do's and Don'ts

### Do:
- **Do** keep every page on the night indigo ground, alternating sections onto the deeper band.
- **Do** use the marigold pill (60px, Mukta 800) for the booking action and nothing else.
- **Do** reserve bulb yellow for light: bulbs, bullet bulbs, turn bulbs, the villa pin, selection and focus.
- **Do** set Latin display in Yatra One and Devanagari display in Kalam 700 with synthesis off; set all other text in Mukta.
- **Do** self-host fonts as woff2 split by `unicode-range`, preloading the display face.
- **Do** spell the villa विला in Marathi.
- **Do** use the bulb string as the section divider and bulb dots as list markers.
- **Do** give every motion a reduced-motion state that shows the finished, lit result.
- **Do** use only photographs of this villa inside photo frames.

### Don't:
- **Don't** add glows, blooms, gradients or colored shadows; shadows are neutral black only.
- **Don't** use bulb yellow for buttons, text or decoration that is not a light.
- **Don't** set Devanagari in Yatra One; it breaks conjuncts.
- **Don't** use pool teal outside photo frames.
- **Don't** add motion beyond the lights-on and the route drive; other states change color only.
- **Don't** treat the uppercase, letter-spaced photo placeholder label as a type style for headings, labels or kickers; it exists only until real photos arrive.
- **Don't** open with a full-bleed pool photo under white type and a row of amenity chips.
