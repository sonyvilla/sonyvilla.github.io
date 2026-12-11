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
  map-ground: "#121538"
  road-minor: "#2B3065"
  road-main: "#464C8B"
  road-trunk: "#61679F"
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
  wordmark:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(40px, 11vw, 64px)"
    fontWeight: 400
    lineHeight: 1
  wordmark-sub:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(24px, 6vw, 34px)"
    fontWeight: 400
    lineHeight: 1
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
  title-choice:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "30px"
    fontWeight: 400
    lineHeight: 1.1
  closing:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(26px, 6.6vw, 34px)"
    fontWeight: 400
    lineHeight: 1.25
  title-small:
    fontFamily: "Yatra One, Kalam, Mukta, serif"
    fontSize: "clamp(24px, 6.4vw, 30px)"
    fontWeight: 400
    lineHeight: 1.15
  body:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 500
    lineHeight: 1.55
  body-wide:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 500
    lineHeight: 1.55
  body-small:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 500
    lineHeight: 1.55
  item-title:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.35
  time:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "clamp(20px, 5.4vw, 28px)"
    fontWeight: 800
    lineHeight: 1.2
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
  caption:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.3
  label-place:
    fontFamily: "Mukta, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.25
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
  column-read: "760px"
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
  lang-choice:
    backgroundColor: "transparent"
    textColor: "{colors.cream}"
    typography: "{typography.title-choice}"
    rounded: "{rounded.pill}"
    padding: "0 28px"
    height: "76px"
  lang-choice-hover:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.night}"
  photo-frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
  photo-placeholder-label:
    backgroundColor: "transparent"
    textColor: "{colors.frame-ink}"
    rounded: "3px"
    padding: "9px 12px"
  video-clip:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
  facility-icon:
    textColor: "{colors.cream}"
    size: "26px"
  info-box:
    backgroundColor: "transparent"
    textColor: "{colors.mist}"
    rounded: "{rounded.frame}"
    padding: "18px 20px 20px"
  time-card:
    backgroundColor: "transparent"
    textColor: "{colors.cream}"
    typography: "{typography.time}"
    rounded: "{rounded.frame}"
    padding: "14px 16px"
  map-label:
    backgroundColor: "{colors.night}"
    textColor: "{colors.mist}"
    typography: "{typography.label-small}"
    rounded: "{rounded.pill}"
    padding: "3px 8px"
  map-label-home:
    backgroundColor: "{colors.bulb}"
    textColor: "{colors.night}"
    typography: "{typography.label-place}"
    rounded: "{rounded.pill}"
    padding: "3px 8px"
---

# Design System: Sony Villa Ambika 2

## Overview

**Creative North Star: "Jhalar Night"**

The site is the villa on the night of a party. A string of bulbs swags across the top of the page and across each section seam, marigold garland strands hang at the edges of the first screen, and everything sits on a deep night indigo. Lettering is warm cream in a festive Indian display face; reading text is a plain, sturdy Devanagari-capable sans. The decoration is drawn from things a host actually hangs up (bulb strings, marigold strings, a leaf), never from abstract ornament.

Density is low and phone-first: one column, large type, one dominant marigold action per screen, generous section padding. On wide screens the first view centers on a single column and lower sections hold a 1040px measure with alternating two-column rows; the rules page reads in a narrower 760px column. Motion is rare and literal: the lights switch on once, the route car drives once, and the villa's own silent clips play while they are on screen. Everything else only changes color on hover.

The world rejects the farmhouse-listing default of a full-bleed pool photo under white type with a row of amenity chips. It has no glows and no gradients; light is shown as flat yellow dots, not as bloom.

**Key Characteristics:**
- Night indigo ground with alternating deeper bands; cream and mist text.
- Bulb yellow only for things that are light; marigold only for booking and garlands.
- Yatra One for Latin display, Kalam 700 for Devanagari display, Mukta for all text.
- Pill-shaped controls, 6px photo frames on neutral drop shadows.
- Bulb-dot list markers, dotted wire connectors, bulb-string section dividers, 1px wire rules between list items.
- Few motions: lights on at load, the car on the route map, and the villa's own muted clips while on screen.

## Colors

A night palette: one cold dark ground, two warm festival colors with strictly separated jobs, a teal reserved for photo frames, and a set of muted indigos that exist only inside the route map.

### Primary
- **Marigold** (marigold): the booking action. Fills every WhatsApp pill and the phone dock, outlines the directions button, underlines contact, footer, Good to know and back links, draws the route on the map, rings the villa pin, and colors the garland flowers. It is the only filled action color on the site.
- **Light Marigold** (marigold-2): hover state of the marigold pills, the second flower on each garland, the "Ambika 2" subtitle (hero, chooser and rules-page home link), and icon strokes inside outlined actions.

### Secondary
- **Bulb Yellow** (bulb): light and only light. Lit bulbs on the string, bulb-dot list markers (steps, route steps, use headings, Good to know, rules list), turn bulbs on the map, the villa pin's center, the car's lamp, the "home" map label, text selection, and the focus ring.
- **Unlit Bulb** (bulb-dim): the off state of any bulb before it lights (string bulbs before load, turn bulbs and step markers before the car passes).

### Tertiary
- **Leaf Green** (leaf): the single leaf at the foot of each garland strand. Nothing else.
- **Pool Teal Frame** (frame), **Frame Ink** (frame-ink), **Frame Rule** (frame-rule): the inside of photo and video frames. Frame is the ground a photo, clip or film sits on while it loads; ink and rule mark a frame whose photo is missing.

### Neutral
- **Night Indigo** (night): page ground, html background, theme color, the language chooser's ground, footer, the 2px ring around turn bulbs, and the ink on every light-filled surface (pill text, current language pill text, hovered chooser pill, map home label). At 88% opacity it is the ground of map labels; at 85% the map credit.
- **Deep Night Band** (night-2): background of alternating sections (every odd section in main) and of the rules page's main body, so the page reads as bands of night. Also the car's glass.
- **Wire** (wire): the bulb-string wire, garland threads, dotted step connectors, 1px dividers between facilities and between rules, the 1.5px border of the Good to know box and the time cards, the footer top rule, and the quiet button's outline.
- **Cream** (cream): display lettering, headings, active link text, the current language pill, the chooser's outline pills, facility line icons and names, the skip link, the gate label, and the car body on the map.
- **Mist** (mist): body copy, secondary text, captions, facility detail lines, time-card labels, inactive language links, and map labels.

### Map
- **Map Ground** (map-ground), **Minor Road** (road-minor), **Main Road** (road-main), **Trunk Road** (road-trunk): the route map only. A ground a step darker than night, with roads stepping lighter as they get bigger, so the marigold route is the only warm line on it.

### Named Rules
**The Light Is Bulb Rule.** Bulb yellow means something is lit. It never fills a button, never colors body text, never decorates a frame. If it is not a bulb, a bullet bulb, a turn bulb, the villa pin, the car lamp, selection or focus, it is not bulb yellow.

**The One Marigold Action Rule.** Marigold is the booking path. A filled marigold pill always means "message the owner"; the same fill is never used for a secondary action. Other choices, such as the language chooser, use cream outlines.

**The Teal Stays In The Frame Rule.** Pool teal appears only inside photo and video frames. It is never used for text, controls or section grounds.

## Typography

**Display Font:** Yatra One (Latin only), falling back to Kalam for Devanagari
**Devanagari Display Font:** Kalam 700
**Body Font:** Mukta (500, 700, 800), with system-ui fallback

**Character:** Yatra One is a hand-cut Indian festival signboard face, warm and celebratory against the night; Mukta is a calm, legible Devanagari-and-Latin sans that keeps the practical text easy to read outdoors on a phone.

All fonts are self-hosted as woff2 and split by `unicode-range` into Latin and Devanagari files. Yatra One ships a Latin subset only, because it cannot form Devanagari conjuncts correctly; Devanagari display text falls through to Kalam 700. On Hindi and Marathi pages the villa name (hero, chooser choices and the rules-page home link) sets Kalam first, so its digits ("2") match the surrounding Devanagari letterforms (Kalam ships a digits-only Latin file for this). Under `:lang(hi)` and `:lang(mr)`, display headings (h1 to h3, the Look inside and Good to know headings, the thanks line, the footer name) switch to weight 700 with `font-synthesis: none`, body line height opens to 1.7, and heading line heights open (h2 and the rules h1 to 1.25) to clear matras.

### Hierarchy
- **Display** (Yatra One 400, clamp(64px, 19vw, 150px), 0.9, tracking -0.005em): the villa name in the hero and the language chooser, in cream. Devanagari pages use Kalam 700 at clamp(60px, 17.5vw, 140px), line height 1.12.
- **Subdisplay** (Yatra One 400, clamp(30px, 8.6vw, 60px), 1.05): the "Ambika 2" line under the name, in light marigold.
- **Wordmark** (Yatra One 400, clamp(40px, 11vw, 64px), 1) and **Wordmark Sub** (clamp(24px, 6vw, 34px), light marigold): the compact villa name that links home from the rules page.
- **Headline** (Yatra One 400, clamp(38px, 10vw, 64px), 1.05): section headings and the rules page title, cream.
- **Title** (Yatra One 400, clamp(28px, 7.4vw, 40px), 1.12): use headings, facility group headings, and "Look inside".
- **Title Choice** (Yatra One 400, 30px, 1.1): the language names on the chooser pills.
- **Closing** (Yatra One 400, clamp(26px, 6.6vw, 34px), 1.25): the rules page's thanks line.
- **Title Small** (Yatra One 400, clamp(24px, 6.4vw, 30px), 1.15): the Good to know heading.
- **Body** (Mukta 500, 18px, 1.55; **Body Wide** 19px from 900px): all reading text, mostly mist. Measures held at 34ch (hero line, 46ch at 20px on desktop), 40ch (use text), 44ch (steps), 60ch (rules intro) and 72ch (rules list).
- **Body Small** (Mukta 500, 16px): the call line under the booking pill, the line asking for the location pin, facility detail lines (such as the kitchen's extra charge), and the footer.
- **Item Title** (Mukta 700, 20px, 1.35): each rule's heading on the rules page; the chooser's trilingual heading uses the same weight and size at 1.45 (first line cream, the other two Mukta 500 in mist).
- **Time** (Mukta 800, clamp(20px, 5.4vw, 28px), 1.2): the check-in and check-out times, over a Mukta 700 15px mist label.
- **Action** (Mukta 800, 20px, 1): text inside marigold booking pills.
- **Label** (Mukta 700, 15 to 17px, 1): language switch (15px), outlined and quiet buttons and the Instagram link (17px). The chooser's sub-line under each language is Mukta 500 15px mist. The footer name uses display at 24px.
- **Caption** (Mukta 700, 16px, 1.3): clip and film captions, mist.
- **Label Place** (Mukta 700, 14px, 1.25): place and villa ("home") labels on the map.
- **Label Small** (Mukta 700, 13px, 1.25): road, direction and gate labels on the map. Map credit uses Mukta 500 at 11px.

### Named Rules
**The Conjunct Rule.** Never set Devanagari in Yatra One. Any display text that can contain Devanagari resolves to Kalam 700 at weight 700 with synthesis off.

**The Display Is Lettering Rule.** Yatra One and Kalam are for the name, section and group headings, use titles, language names on the chooser and the rules page's thanks line. Buttons, labels, lists, times and body copy are always Mukta.

## Layout

Phone-first single column with a 20px gutter. Sections pad 56px top and 8px bottom (the last one 56px bottom); alternating sections take the deeper night band, so each seam is a color change rather than a rule. A bulb string band (86px tall, full viewport width) crosses the top of the How and footer areas as the section divider.

From 900px the gutter becomes 64px, body steps to 19px, and section content holds a 1040px column (`padding-inline: max(gutter, (100% - 1040px) / 2)`), with 96px section padding. The first view centers: name, line and the 420px-wide booking pill stacked above the photos at column width. The hero is a strip of four photos that opens on the pool by day, then the pool lit blue at night, the gazebo at dusk and the lit path: on phones a swipe strip of 4:3 frames at 86% width (the next photo peeks in, scroll-snap), on desktop all four in one 21:9 row (1.4fr / 1fr / 1fr / 1fr, 10px gap). Use rows become two-column (1.3fr / 1fr, alternating sides, 48px gap). Facilities stack their three groups with 30px gaps on phones and sit in three equal columns with 48px gaps on desktop. How splits heading and booking pill left, steps and the Good to know box right (1fr / 1.2fr, 64px gap). Where splits map and route text (1.15fr / 1fr, 56px gap).

The villa section opens with the 16:9 party film at full width, then five photos of the villa at dusk and night (blue-lit pool first and larger, then the gazebo at dusk, the turquoise pool, the lit path and the gazebo at night): on phones the first runs full width above a two-column grid of the other four; on desktop they sit in three columns with the first spanning two rows. "Look inside" follows: five 9:16 clips in a horizontal swipe strip on phones (58% wide each, 10px gaps, snapping, bleeding to the screen edges), and five equal columns on desktop. The footer becomes text left, language switch right.

The rules page is a Read-mode page in the same world: a compact night header (bulb string, language switch at top right, the wordmark linking home; no garland strands) over a deep-night main body padded 40px top and 56px bottom on phones, held to a 760px column with 72px / 96px padding on desktop. Two time cards sit side by side (12px gap) above the rule list.

The first-visit language chooser on "/" is a fixed full-screen night layer over the home page (the page behind it is inert), with its own bulb string and garland strands, the villa name, the trilingual heading and three stacked choice pills (12px gaps). On desktop its contents center in a 520px column.

On phones a fixed marigold booking dock (12px from the edges, above the safe area) slides up once the page's own booking buttons have scrolled out of view; it is hidden from 900px.

## Elevation & Depth

Depth comes from tonal bands of night and a single neutral drop shadow under objects that sit on the page (hero photos, use photos, the party film, the map, the phone dock). Shadows are pure black at low opacity with a negative spread, so they read as weight, never as glow. Gallery photos, clips, the Good to know box and the time cards sit flat. Nothing is lit with colored shadows, blur halos or gradients.

### Shadow Vocabulary
- **Frame Drop** (`box-shadow: 0 14px 30px -14px rgba(0, 0, 0, .55)`): hero and use photo frames, the party film, and the map.
- **Dock Lift** (`box-shadow: 0 10px 28px -8px rgba(0, 0, 0, .6)`): the fixed phone booking dock only.

### Named Rules
**The No Glow Rule.** Light is a flat yellow dot. No glows, no gradients, no colored shadows; every shadow is neutral black.

## Shapes

Two shapes dominate: the full pill (999px) for every interactive control (booking pills, outlined and quiet buttons, language links, chooser choices, skip link, map labels), and the circle for every light (bulbs, bullet bulbs, turn bulbs, villa pin). Photo frames, video frames, the map, the Good to know box and the time cards use gently rounded corners (6px). Focus rings carry a 4px radius; the map credit 4px. The photo-placeholder label's 3px corner is a scoped exception that exists only while a photo is missing. Dividers are drawn, not ruled between sections: a swagged wire with hanging bulbs, and dotted 2px wire lines connecting step bulbs; inside a list, items are separated by a 1px wire line. Icons are inline SVG line or fill drawings: 20 to 24px in actions, 26px cream 1.6px-stroke line drawings for facilities.

## Components

### Buttons
Round, warm and unmistakable; the booking pill is the loudest object on any screen.
- **Shape:** full pill (999px).
- **Primary (booking):** marigold fill, night text, Mukta 800 20px, 60px tall, 28px side padding, 12px gap to a 24px WhatsApp glyph. Full width on phones in the hero, capped at 420px in How, at least 320px on the rules page.
- **Hover / Active:** fill shifts to light marigold over 0.2s; active nudges down 1px. Focus shows the global 3px bulb-yellow outline at 4px offset.
- **Outline (directions):** 2px marigold border, cream text, 52px tall; the icon stroke is light marigold. Hover fills marigold with night text and icon.
- **Quiet (replay):** 1.5px wire border, mist text, 52px tall. Hover turns text cream and border mist.

### Language Switch
- **Style:** a row of Mukta 700 15px pills, 36px tall, mist text. The current language is a cream pill with night text. Hover brings text to cream. Sits under the bulb string at top right on phones (home and rules pages), and in the footer. A tap on it is remembered as the visitor's language.

### Language Chooser (first visit, home page only)
A full-screen night layer shown on "/" to a visitor with no saved language, unless the link carries a hash.
- **Heading:** "Choose your language" in English, Hindi and Marathi, stacked (Mukta 700 20px cream, then Mukta 500 mist).
- **Choices:** three cream outline pills (2px cream border, 76px tall, 28px side padding): the language name in display type (Title Choice; Kalam 700 for हिंदी and मराठी) at left, a Mukta 500 15px mist sub-line at right. Hover fills cream with night text. Marigold is not used here; it stays reserved for booking.
- **Behavior:** the bulb string lights on as in the header. The choice is saved (`sv-lang`); English fades the layer out over 0.45s, Hindi or Marathi go to their page, and a returning Hindi or Marathi visitor is sent straight there. Escape closes it.

### Links
- **Style:** contact, footer, Good to know and back links are cream, bold, with a 1.5px marigold underline at 0.24em offset; hover turns the underline bulb yellow. The Instagram link reveals its marigold underline only on hover, with a light marigold icon. The link under the route that asks the owner for the location pin is mist with a marigold underline at Body Small, turning cream on hover.

### Photo Frame
- **Corner Style:** 6px, overflow clipped.
- **Background:** pool teal frame behind the image.
- **Shadow Strategy:** Frame Drop on hero and use photos; gallery photos sit flat.
- **Ratios:** 4:3 for the phone hero strip and uses, one 21:9 row for the desktop hero strip; the gallery holds the two night photos not in the hero (turquoise pool, gazebo at night), 4:5 side by side on phones and 16:10 side by side on desktop (with three or more photos the first is the larger frame and the rest fill an even grid).
- **Pending state:** a frame without a photo shows a dashed 1.5px frame-rule box (3px corners) with frame-ink text naming what will go there. This is a placeholder, not a pattern (see Do's and Don'ts).

### Villa Film and Clips
Real footage of this villa, silent.
- **Film:** a 16:9 guest party film leading the villa section, 6px frame on pool teal with Frame Drop, Caption below.
- **Clips:** five 9:16 portrait clips (hall, kitchen, bedroom, lawn and gazebo, pool) under "Look inside", 6px frame on pool teal, flat, Caption below each.
- **Behavior:** muted and looping, they play only while on screen and pause when they leave it. By the owner's decision they autoplay whatever the reduced-motion setting; tap, Space or Enter pauses or resumes, and a user pause sticks. If the browser refuses autoplay, its own play control shows.

### Facilities
Three groups (pool and outdoors, indoors, comforts), each under a Title heading. Each item is a 26px cream line icon (1.6px stroke, round caps and joins) in a 28px column, 14px from a cream item name, with 9px vertical padding and a 1px wire divider between items (none after the last). An optional detail line sits under the name in Body Small mist, for facts such as the restaurant or the kitchen's extra charge.

### Guest Quotes
Real Google reviews only (src/reviews.json), trimmed but never reworded; Hindi and Marathi pages say they are translations. A lead quote in the display face (clamp 28–44px, Kalam 700 for Devanagari) at 26ch, with marigold-2 quote marks, the opening one hanging into the gutter. The rest sit as Body text in cream, max 60ch, each above a 1px wire rule; two columns from 900px. Each caption is five 18px drawn stars in bulb and the reviewer's first name and initial in 16px bold mist. A closing line in Body Small mist names the source and links to the Google listing (link style).

### Good to Know Box
A small notice inside How to book: 1.5px wire border, 6px corners, 18px / 20px padding, no fill. Title Small heading in cream, three short facts as a list with 9px bulb dots, then a link (link style) to the rules page.

### Rules Page
- **Header:** night ground, bulb string, language switch, and the Wordmark (cream "Sony Villa" with light marigold "Ambika 2") linking home.
- **Time Cards:** two cards side by side, 1.5px wire border, 6px corners, 14px / 16px padding; a Mukta 700 15px mist label over the time in cream at Time size.
- **Rule List:** each rule is an Item Title in cream with mist body text, a 12px bulb marker at left (28px indent) and a 1px wire divider below, 18px vertical padding.
- **Close:** a Closing thanks line in cream display type, then the booking pill and a back link side by side (wrapping on phones).

### Bulb String (signature)
An 86px band: a wire swagged in 200px spans with seven 4.6px-radius bulbs per span, each on a short cap. It renders as a repeating CSS background without JS and is redrawn as inline SVG with JS. In the header and the language chooser the bulbs start unlit and switch on left to right over about 1.2s on load (0.9s fill transition each, staggered); with reduced motion they start lit. As a band it crosses section seams and the footer top.

### Garland Strands (signature)
Two vertical strings at the edges of the first screen: alternating marigold and light marigold flowers on a wire thread ending in one leaf-green leaf. 16 by 92px on phones, 28 by 262px from 900px. Home header and language chooser only; the rules page goes without.

### Bulb Lists
Ordered steps and route steps use a 12px bulb-yellow dot in place of numbers; booking steps join consecutive dots with a 2px dotted wire line. Use headings carry the same dot in a 14px marker column. Rule lists use the 12px dot with wire dividers; the Good to know list uses a smaller 9px dot.

### Route Map (signature)
A drawn map from OpenStreetMap roads on the map ground: minor roads at 3px, main roads at 7px, trunk roads at 11px, round caps. The route drives NH 53, onto SH 250, into the Ambika Farms 2 main entrance, along the internal roads to the owner's turn point and on to the villa. It is drawn in marigold at 30% opacity and overdrawn at full marigold as the car (cream body, night-2 glass, bulb lamp) drives it, keeping left; each stretch takes time in proportion to its length with a short pause at every turn, and the car fades out over 0.4s on arrival. Turn bulbs (14px, 2px night ring) and their step markers go from unlit to bulb as the car passes; the villa pin is a 22px bulb dot with a 4px marigold ring. Labels are pills of night at 88% opacity: road and direction labels mist at 13px, the gate label cream at 13px, places cream at 14px, and "home" a bulb pill with night text at 14px. Credit sits bottom right. Reduced motion and no-JS show the full route lit; a quiet replay button runs it again.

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
- **Do** give every motion a reduced-motion state that shows the finished, lit result; the villa's own muted clips and film are the owner's exception and keep playing, with tap, Space or Enter to pause.
- **Do** use only photographs and footage of this villa inside photo and video frames.
- **Do** use cream outline pills for non-booking choices such as the language chooser.

### Don't:
- **Don't** add glows, blooms, gradients or colored shadows; shadows are neutral black only.
- **Don't** use bulb yellow for buttons, text or decoration that is not a light.
- **Don't** set Devanagari in Yatra One; it breaks conjuncts.
- **Don't** use pool teal outside photo and video frames.
- **Don't** add motion beyond the lights-on, the route drive, the chooser fade and the villa's own clips; other states change color only.
- **Don't** treat the uppercase, letter-spaced photo placeholder label as a type style for headings, labels or kickers; it exists only while a photo is missing.
- **Don't** open with a full-bleed pool photo under white type and a row of amenity chips.
