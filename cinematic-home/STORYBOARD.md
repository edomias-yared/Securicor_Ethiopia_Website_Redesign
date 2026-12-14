# STORYBOARD: Securicor Ethiopia home page

Each act's scroll behaviour comes from a different device family, and no family appears twice in a row.

| # | Beat | Device | Span (desktop / phone) | Why this device |
|---|---|---|---|---|
| 1 | Recognition | Layered parallax and pointer depth | 160vh sticky / 140vh | Real people in front of their own street. The planes separate as you scroll. |
| 2 | Intrigue (quiet) | Typography: words light up as they pass | Natural flow, about 190vh | Reading is the action, and there are no pictures. Silence before the peak. |
| 3 | Reveal (**peak**) | Pinned stage with a shield-shaped clip-path aperture (signature) | 380vh / 300vh | A change of state: the crest becomes a doorway. |
| 4 | Substance | Sticky editorial with a clip-wipe for each service | 3 blocks, about 270vh / stacked on phone | One frame holds while you read, so it stays calm and clear. |
| 5 | Range | SVG route lines drawn by scroll position | Natural flow, about 120vh | Lines spreading out from the head office show reach. |
| 6 | Trust | Horizontal pan, pinned on desktop | Track width plus 100vh / a grid on phone, so nothing scrolls sideways | Moving sideways reads as "many", where moving down reads as an argument. |
| 7 | Commitment | Held composition, no scroll motion | 100vh | The page stops and waits. |

## Act notes

### 1. Hero
**Layers, from back to front:**
1. A navy duotone of the fleet and street, with the guards painted out of it.
2. The SECURICOR masthead in white, Archivo 125 wide at weight 800.
3. The three guards, cut out in full colour.
4. A ground fog: a navy gradient over their boots and the text area.
5. The real h1 and the buttons.

**On scroll:**
- the street plate scales from 1.0 to 1.12 and drifts down
- the masthead rises faster than the page
- the guards stay put and scale down slightly
- the fog thickens

On desktop the pointer tilts the planes by a few pixels each. On phones the scene is cropped to centre on the guards.

### 2. Night
The section is dark #070A26 and has three lines, about 7vw tall, left-aligned at different indents:
> Offices close.
> Gates lock. Lights go down.
> Someone has to stay awake.

Each word goes from 15% to 100% opacity as its line crosses the middle of the screen. A smaller closing paragraph covers the founding facts and 24/7 support.

### 3. Keys (peak)
| Progress | What happens |
|---|---|
| 0 to 0.35 | The keys slide in from each side, horizontal, and rotate to plus and minus 45°. |
| 0.35 to 0.45 | They lock into an X, with a small settling pulse. The line "With Securicor, security at the core." appears. |
| 0.42 to 0.62 | The red and white shield outline draws around the keys. |
| 0.62 to 0.95 | The shield polygon becomes a clip-path that grows past the corners of the screen, revealing the team photo. The keys scale up and fade. |
| 0.95 to 1 | A caption sits on the photo: "The people behind the shield." |

### 4. Services
**Desktop:** the left column holds three text blocks. The right column holds a sticky 100vh frame. The frame layers are:
1. guarding photo
2. CCTV diagram (an SVG camera with a sweeping field of view over a site plan; there is no company CCTV photo, so none is faked)
3. cleaning photo

Each layer wipes in with `clip-path: inset()` as its text block reaches the middle of the screen.

**Phone:** each block shows its own picture inline, revealed with the same wipe.

### 5. Ground
The map is drawn from Ethiopia's real outline data. Seven routes draw out from Addis Ababa with `stroke-dashoffset`, timed by the section's position on screen. The location names stay readable as a list beside the map.

### 6. Clients
The 35 client logos sit on white tiles in one track, grouped as international organisations, embassies and companies.
- **Desktop:** the section is pinned and the track's sideways movement is tied to scroll.
- **Phone:** a 3-column grid, so nothing scrolls sideways.

### 7. Close
Navy, with the saluting guard cut out on the right and the shield above the headline. It shows:
- the headline "Tell us what you need protected."
- a Call button and an Email button
- every number, the email address and the address written out as text
- a Get directions link

A slim legal line sits at the very bottom. Nothing fades out.

## Reduced motion
- No pinning: the tall sections collapse to their content height.
- Every scene shows its finished state: the keys locked, the shield open beside the team photo, the routes drawn, all words lit.
- No parallax.
