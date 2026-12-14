# BRIEF: Securicor Ethiopia, cinematic home page

**Self-authored under explicit creative delegation.** On 8 Dec 2026 the client (Edomias Yared, brand designer) answered the discovery card. He asked me to "assess it from a Creative Director + Senior UX/UI Designer + Creative Developer + Motion Designer + Frontend Architect + QA Engineer point of view and make the decision" on two points: where the page lives, and the creative direction. He chose **Home as the flagship** and **distinct scenes** (rather than one continuous world).

The decisions below are mine unless marked *client*. Facts come only from the existing site and the canvas redesign. Nothing has been invented: no new numbers, no testimonials, no awards.

## Decisions on format
- **Where:** a standalone, published web page built to scroll. Scroll scenes cannot play on a design canvas, because artboards are drawn at full height and the viewer pans across them rather than scrolling. The canvas redesign stays as the design reference and holds the inner pages.
- **Scope (client):** the home page only. Its navigation jumps between the scenes on the page, and its close carries the full contact details, so it works as a page on its own.
- **Structure (client):** distinct scenes. Each act scrolls in a different way.

## The eight discovery topics (authored)
1. **Vibe:** composed, watchful, disciplined, warm-hearted. References from other media:
   - a military passing-out parade at dawn
   - the stillness of a night-shift guard post
   - the cover of an official commemorative booklet
2. **Journey:**
   - who they are, shown as real people
   - the hours when nobody else is watching
   - the promise in the logo
   - what they actually do
   - where they operate
   - who already relies on them
   - how to reach them
3. **Energy:**
   - The hero is composed and confident.
   - The night section is the quietest act on the page.
   - The keys scene is the loudest moment.
   - Services and locations are calm and clear.
   - The client parade has a little momentum.
   - The close is still.
4. **Feeling, stage by stage:** recognition, then hush, then relief and pride (the peak), then clarity, then reach, then credibility, then resolve. **The one moment:** the logo's two keys lock together and the shield opens onto the actual team.
5. **What no other security site does:** its own crest becomes the doorway into the company. The crossed keys in the Securicor shield are not decoration; they are scrolled into place by the visitor.
6. **Distance from premium-minimal:** moderate. The approach is official and editorial: navy and red fields, a heavy wide masthead, real uniforms. There are no neon effects and no futurism. A security company has to look like it would turn up on time.
7. **Continuous world or distinct scenes (client):** distinct scenes.
8. **Assets:**
   - seven real company photos (guards, the fleet, cleaning staff, the full team)
   - the shield logo the client uploaded
   - 35 client logos
   - the Ethiopia location map data

   There is no video and no image-generation key. Everything visible comes from these company assets or is drawn in code.

## Feeling curve
| Act | Feeling | What on screen causes it |
|---|---|---|
| 1 Hero | Recognition, assurance | Three real guards stand in full colour in front of a navy-toned street. The SECURICOR masthead sits behind their heads, like a magazine cover. |
| 2 Night | Hush, attention | Dark, empty space. A few large lines light up word by word: offices close, someone stays awake. |
| 3 Keys (**peak**) | Relief, pride | Two keys swing in, cross and lock, and the shield draws around them. The shield then opens like a door onto the whole team in daylight. |
| 4 Services | Clarity | One photo frame stays still while three plain service descriptions pass beside it, and the photo is wiped over for each one. |
| 5 Ground | Reach | Lines draw out from Addis Ababa to seven other locations as you scroll. |
| 6 Clients | Credibility | 35 client crests travel sideways past the visitor. |
| 7 Close | Resolve | A single guard salutes beside the call to action. The page stops moving and holds. |

**Peak sentence:** "The keys on their logo lock together as you scroll, and the shield opens onto the real team." It lives in Act 3, which has the most scroll room on the page (380vh on desktop, 300vh on phones).

**Tell-someone sentence:** "It's the site where you turn the key on the company's crest and walk through it to meet the people."

**Authored silence:** in Act 2, the space between the lines is deliberate. It is the pause before the peak, not dead scroll.

## Grammar
I called the grammar **"Crest and duty roster".** The page is made of separate scenes joined by the crest:
- **Navigation:** a slim bar that is transparent over the hero and becomes solid navy afterwards. It links to the scenes by name.
- **Ending:** a held still image (the salute) rather than a fade-out.
- **Not allowed:**
  - a continuous camera flight
  - a scroll arrow
  - section counters
  - a stats counter (apart from real founding facts written as text)

The skill's reference library (the grammar list, fingerprint registry, engine and scripts) was not installed in this session. Only SKILL.md was present. So this grammar is defined from first principles, there is no earlier fingerprint row to compare against, and the small scroll engine is written into the page.

## Signature move
**Turning the key.** Two keys, drawn from the Securicor crest (one with a square bow, one with a three-ring bow), rotate into the crest's X as you scroll. The red and white shield outline then draws around them. Finally the shield shape grows into an aperture: a clip-path polygon that scales up until the full-bleed team photo fills the screen. This is written as bespoke JavaScript inside the page.

## Type and colour
- **Type:** Archivo variable only. The wide setting (125) at weight 800 is used for the masthead and headlines; the normal width is used for body text. Brand red is used only for lines and buttons; no text is coloured red.
- **Colour:** navy #0D1238 (dominant), Securicor blue #1E2A8C (support), red #D42A2F (accent), white.
