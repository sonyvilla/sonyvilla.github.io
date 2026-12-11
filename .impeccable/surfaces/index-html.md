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
- Where section: a route map drawn from OpenStreetMap roads (tools/make_map.py) with a car that drives the last stretch from Amravati Road (NH 53) at Bazargaon to the villa when the map scrolls into view; each turn bulb and its step light as the car passes, with a replay button and an "Open directions in Google Maps" link to the villa location from the owner, 21.121536, 78.771468. User request; this is the page's second motion, the header lights stay the first. Reduced motion and no-JS show the full route lit. Map data credited to OpenStreetMap.
- Marathi uses विला, not व्हिला (user correction).
- Route correction (owner): the southern lane off SH 250 is fenced; guests enter at the Ambika Farms 2 main entrance (21.126259, 78.773271). The drive now goes NH 53, left onto SH 250, right into the main entrance after about 2.2 km. OSM has no internal roads that reach the villa (mapped layout roads end 160-250 m short), so entrance to villa is a dashed line with "follow the internal road, call us if you need help", not invented turns. The car keeps left (Indian traffic) by a 5px offset; the map stays north-up, so a car from Nagpur (east) enters from the right edge.
- First-visit language chooser on "/" (user request): full-screen, trilingual heading, three cream outline pills (marigold stays reserved for booking). Choice saved in localStorage (sv-lang) from the chooser or the toggle; "/" then redirects a saved हिंदी/मराठी visitor; links with a hash or to /hi/ /mr/ skip it.
- Road name source: the owner's shared Google Maps link resolves to "Sony villa Ambika 2 Bazargaon Nagpur, Panjara Rd, Bajargoan Panjara"; OSM tags the road ref=SH250 only. The map label and step 2 combine both ("SH 250 · Panjara Road").

- Facilities section (user request): the owner's 12 facilities in three groups (pool and outdoors, indoors, comforts), cream line icons, wire dividers; overnight stay copy says family or group.

- Real photos and clips (user supplied): night pool leads the first viewport (phone); on desktop the frame is a trio of night shots (gazebo, pool, path). Uses carry bedroom, poolside seating at night, dusk deck. The villa section holds three photos and a strip of five silent H.264 clips (hall, kitchen, bedroom, lawn and gazebo, pool) that play only while on screen; tap, Space or Enter pauses. WhatsApp draft uses the owner's format (date, guests, type of guest).

- Inside route (owner): from the main entrance follow the internal road about 450 m to the owner's checkpoint 21.123024, 78.771513, turn left, straight about 170 m to the villa (villa at 21.121536, 78.771468). The map draws it solid on the mapped layout roads (latest OSM, 2 Dec 2026), no dashed stretch; the car still enters NH 53 from the right (Nagpur is east), as the owner confirmed.

- Rules and guidelines (owner): own page per language (/rules/, /hi/rules/, /mr/rules/), Read mode in the same world; the home page carries a Good to know box (times, ID, deposit) in How to book plus footer links. Chosen over an FAQ so firm rules stay firm and the owner has one link to send. Facilities add TV and Aquaguard water purifier; the kitchen notes its extra charge. A guest drone film of a party night (trimmed 37 s, silent, autoplays) leads The villa section. Clips and the film always autoplay when on screen, regardless of reduced-motion (owner's call); tap pauses.

- Hero is a strip of four photos opening on the daytime pool (owner's choice), then the blue-lit pool, gazebo at dusk and lit path: swipe strip on phones, one row on desktop. The gallery keeps the two other night photos. Google Maps directions pass the main entrance and the turn point as waypoints (main entrance, owner checkpoint) so Google follows the same route as the drawn map. Time cards on the rules page are cream (Light Is Bulb Rule kept).

- What guests say (user request, 2026-12-11): five real 5-star Google reviews pasted by the owner's family, between the gallery and How to book. One lead quote in the display face with hanging marigold quote marks, then four along 1px wire rules (two columns on desktop), each with five bulb-colored drawn stars and a first name plus initial. English is the reviewer's own wording, trimmed only; hi/mr are marked as translations. Data lives in src/reviews.json. Left out: a review that describes services the villa does not offer (breakfast, activities), a 4-star review, a possible family member's review, and two with heavy typos. No review or aggregateRating schema (Google treats self-serving reviews as ineligible). With six sections the page ends on the plain night, so the footer lifts to night-2.

- Facilities: the kitchen's "available at an extra charge" line removed from the home page (owner, 2026-12-11); the rules page keeps its kitchen rule.

## Unresolved

- Hindi and Marathi copy needs a native speaker's check.
- Capacity; check-in/out times; house rules.
- Custom domain later (sonyvilla.in was free on 2 Dec 2026).
