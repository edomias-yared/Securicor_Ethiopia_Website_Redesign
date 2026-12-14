# TEST REPORT: Securicor Ethiopia cinematic home page

All tests ran headless in Chromium driven by Playwright, against the page served locally. I also opened it once in the real Claude artifact viewer emulator. **I did not test on a real phone or tablet.**

## Viewports
I walked the whole page at **320×640, 390×844, 768×1024, 1024×768, 1440×900 and 1680×1050**, taking 26 screenshots each. For the hero I added one check at 390×844 and one at 320×640.

At every size:
- the page never scrolls sideways (scrollWidth equals viewport width, and no element sits outside it)
- there are no console errors and no failed requests
- once the page is scrolled to the end, every word in the night section has reached full opacity

## Reduced motion
I checked reduced motion at 1440×900 and 390×844:
- Nothing is pinned, and every scene shows its finished state.
- The keys sit locked in the blue shield above the team photo.
- The routes are fully drawn.
- The services use the stacked layout with a picture for each service.
- The clients show as a wrapped grid.

## Interactions verified
| Check | Result |
|---|---|
| Phone menu | Opens and closes. `aria-expanded` and the button label update. Choosing a link closes the menu and jumps to the section (#clients landed 72px below the top, under the nav). Escape closes it. |
| Keyboard tab order (desktop) | Logo, Services, Locations, Clients, Contact, Talk to our team, then the hero buttons, then the close buttons. The hidden phone menu no longer takes focus; this was a bug, now fixed. |
| Pointer depth (desktop) | Moving the pointer shifts the guards, masthead and street plate by different amounts. |
| Scrolling back up | The keys scene at 20% looks identical before and after visiting 80%. Every scene's state is calculated from the scroll position alone. |
| Resizing | Going from phone to desktop recalculates the client pan height (3.3k px). Going back to phone switches it to `auto`. Nothing scrolls sideways afterwards. |
| Peak sequence | Screenshots at 0, 20, 38, 50, 62, 75, 88 and 100% show the keys entering, locking, the shield drawing, the photo appearing inside the shield, the aperture filling the screen, and the caption. |

## Bugs found and fixed
1. **Hero masthead overflowed the screen at 1440px and did not sit behind the guards' heads.** I replaced the cqw-based size with a measured fit to 94% of the viewport width, placed from the guards' real position.
2. **The street plate stopped short of the right edge**, leaving a dark strip: the global `img{max-width:100%}` capped its width at 100%. I gave the plate `max-width:none`.
3. **On phones and tablets the headline sat on top of the guards' bright vests.** The guards are now sized and anchored in JavaScript from where the copy block starts, so only their legs pass under the dark fog. The headline no longer drifts upward on portrait screens.
4. **The masthead crossed the nav brand while scrolling on phones.** It now fades out faster.
5. **In the close, the email address broke in the middle of a word.** I added a line-break opportunity before the @.
6. **On phones the close opened with a full-screen photo of the guard.** The saluting guard now comes after the contact details, so he is the last image on the page.
7. **With reduced motion, the services frame showed the cleaning photo next to every service.** Reduced motion now uses the stacked layout, with a picture for each service.
8. **The hidden phone menu sheet could take keyboard focus on desktop.** It now uses `visibility:hidden` while closed.
9. **The client pan took 8,000px of scroll, which was longer than the peak.** It now uses 36% of the track distance (about 3,300px at 1440×900), shorter than the keys scene's 3,420px.
10. **The first frame of the keys scene was empty.** The keys now start partly on screen.

## Feel check
I scrolled the page cold and wrote down how each act felt:
- Hero: assured
- Night: hush
- Keys: lift and arrival
- Services: clear
- Ground: spreading
- Clients: a parade
- Close: settled

This matches the curve in BRIEF.md. The peak shows the biggest visual change and has the most scroll room. The last screen holds on the salute and the legal line instead of fading away.

## Limitations, stated plainly
- **No real-device testing.** iOS Safari, touch-scroll momentum and Low Power Mode were not tested. Sticky pinning and `svh` units are widely supported, but please check on an actual phone.
- **Fonts during testing:** the test machine cannot reach Google Fonts. Local screenshots used the same Archivo font, injected from npm. The viewer emulator fell back to a system sans-serif. The published page loads Archivo from Google Fonts, which the artifact host allows.
- **Scroll tooling:** the scroll-craft skill's engine, harness scripts and fingerprint registry were not installed (only its SKILL.md was present). I wrote the scroll engine and test harness for this page, and there was no earlier fingerprint row to compare against.
- **No video:** there is no company footage and no image-generation key. All imagery is the company's own photos, the client's logo, and SVG drawn in code. The guard cut-outs were made with an on-device segmentation model (rembg). The street plate behind the hero guards was inpainted with OpenCV, blurred and tinted navy; its edges are soft rather than perfect.
- **No CCTV photo:** none of the company's photos shows CCTV work, so that service is shown with a drawn site plan with cameras instead of a stand-in photo.
- **Contact links:** `tel:` and `mailto:` links may not open from inside the artifact viewer, so every number and the email address are also shown as text.
- **Inner pages:** these stay in the design canvas. This page is the home page only, as agreed.
