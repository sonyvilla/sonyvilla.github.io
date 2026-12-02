---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: ["hi/index.html","mr/index.html"]
---

# Surface: home page (index.html, hi/, mr/)

Mode: Persuade. A Nagpur visitor, usually on a phone from Instagram or a WhatsApp share, decides the villa suits their night, party or shoot and messages the owner. Primary action: WhatsApp chat to 94201 37959 with a prefilled booking message; calls to either number as the secondary path; Instagram as proof. No prices, no calendar. Photos pending from the owner; placeholders are labeled until they arrive.

## Direction contract

THESIS: The villa on the night of your party: a string of lights swagged over the page and marigolds at its edges. It refuses the farmhouse-listing default of a full-bleed pool photo with white type and a row of amenity chips.

OWN-WORLD: Night indigo ground (#16193A) with a deeper band (#1E2250) for lower sections; warm bulb yellow (#FFC45C) only for light (bulbs, bullet bulbs, small highlights); marigold (#F08A1C, lighter #F6A532) for the booking action and garland strands; cream lettering (#F6EFE3) and mist text (#CFCBE6); pool teal only inside photo frames. Yatra One for display in Latin and Devanagari, Mukta for text. Pill buttons, bulb-dot list markers, 6px-radius photo frames on neutral shadows. No glows, no gradients.

STORY: In one screen the visitor reads the name, that it is a private 3BHK villa with its own pool in Bazargaon, what it is for (a night, a party, a shoot), and taps WhatsApp. Scrolling shows the three uses, the villa's photos, how booking works, and where it is; the WhatsApp action stays reachable on phones.

FIRST VIEWPORT: Phone 390x844: bulb string across the top edge, marigold strands hanging at both sides, language switch under the string at right; "Sony Villa" in Yatra One about 74px cream over two lines, "Ambika 2" in marigold about 34px; one sentence of mist text; a 4:3 pool photo frame; the marigold pill "WhatsApp to book" fully visible above the fold with call numbers and the Instagram link beneath. Desktop: centered column, the action above a wide photo. Signature interaction: the lights switch on along the string once on load (dim to lit, left to right, about 1.2s); nothing else animates beyond hover color. Reduced motion: lights start lit.

FORM: Jhalar Night, position 1 on the ordered list (IMPECCABLE’S PICK), seed:bba8c1ee75bcdea8.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## User additions (after the direction round)

- Instagram link next to the booking actions and in the footer (user request).
- Where section: a route map drawn from OpenStreetMap roads (tools/make_map.py) with a car that drives the last stretch from Amravati Road (NH 53) at Bazargaon to the villa when the map scrolls into view; each turn bulb and its step light as the car passes, with a replay button and an "Open directions in Google Maps" link to the owner's shared point 21.120863, 78.772203. User request; this is the page's second motion, the header lights stay the first. Reduced motion and no-JS show the full route lit. Map data credited to OpenStreetMap.
- Marathi uses विला, not व्हिला (user correction).
- Road name source: the owner's shared Google Maps link resolves to "Sony villa Ambika 2 Bazargaon Nagpur, Panjara Rd, Bajargoan Panjara"; OSM tags the road ref=SH250 only. The map label and step 2 combine both ("SH 250 · Panjara Road").

## Unresolved

- Real photos (pool, pool at night, bedrooms, a party setup, a shoot).
- Hindi and Marathi copy needs a native speaker's check.
- Capacity; check-in/out times; house rules.
- The drive directions come from OpenStreetMap routing; the owner should confirm the turns match the real lane.
- Custom domain later (sonyvilla.in was free on 2 Dec 2026).
