# Vigneshwar & Sandhiya — Wedding Invitation Website
### Technical details (round 6, cinematic storyboard design)

Live preview: https://claude.ai/artifact/3cogVQt3ZKuMGrPTfW6bDb

---

## 1. At a glance

| | |
|---|---|
| Type | Single-page static website. No server code, no framework, no build tools needed to host it |
| Languages | HTML5, CSS3, plain JavaScript (ES2020) |
| Animation | GSAP 3 with ScrollTrigger, ScrollSmoother and SplitText (free, including commercial use, since GSAP 3.13) |
| Graphics | HTML5 Canvas 2D (camera aperture, dust particles, scratch cards, sparkle burst) |
| Audio | Web Audio API (seamless loop, synthesised shutter click), with an HTML `<audio>` fallback |
| Fonts | Self-hosted WOFF2: Playfair Display (variable), Montserrat 300–600, Great Vibes, Noto Serif Tamil (subset) |
| Images | The couple's photos (V Moments shoot), converted to WebP; separate hero crops for desktop and mobile |
| Total size | About 980 KB, of which the music is 340 KB |
| Browsers | Current Chrome, Safari (iOS 15.4+), Edge and Firefox. Uses CSS `:has()`, `svh` units and container query units |
| Responsive | Mobile under 768 px, tablet 768–1023 px, desktop from 1024 px. Tested at 375×667, 390×844 and 1440×860 |
| Accessibility | Keyboard navigation, focus rings, ARIA labels, Esc closes overlays, `prefers-reduced-motion` support |

---

## 2. Folder structure

```
vigneshwar-sandhiya-cinematic/
├── index.html                ← the whole site (HTML + CSS + JS in one file)
├── assets/
│   ├── gsap.min.js, ScrollTrigger.min.js, ScrollSmoother.min.js, SplitText.min.js
│   ├── dheema.mp3            ← background music
│   ├── photos/               ← hero-wide, hero-tall (mobile), story1–3, g1–g9 (gallery)
│   ├── bokeh.webp  temple.webp  ← venue backgrounds
│   └── fonts/                ← playfair, playfair-italic, montserrat-300…600, greatvibes, tamil (.woff2)
└── source/
    ├── source-template.html  ← editable source (same as index.html, with __MAP__ / __IG__ placeholders)
    ├── build.py              ← fills in the links and writes index.html
    └── art-scenes.html       ← code that paints the placeholder scenes
```

To run it locally, serve the folder over HTTP (opening the file directly blocks the music fetch):
`python -m http.server 8000`, then open http://localhost:8000.

---

## 3. Editing content: the `CONFIG` block

Near the top of the `<script>` in `index.html`:

```js
const CONFIG = {
  photos:  { hero:null, story1:null, story2:null, story3:null },   // put paths like "assets/photos/hero.jpg"
  gallery: [ { src:null, ph:"assets/hills.webp", caption:"Golden hour" }, … ],  // add or remove frames freely
  whatsapp: "",            // e.g. "919876543210": RSVP/wish fallback number
  mapUrl, mapEmbed,        // Google Maps link and embed
  music:  { src, loopStart:6.223, loopEnd:20.919, crossfade:1.0, volume:.72 },
  events: { eve:{…}, muh:{…} },   // Google Calendar times (UTC)
  location: "…"
};
```

Recommended photo sizes:
- **Hero:** landscape, about 2400×1500 px.
- **Polaroids:** about 1000×1200 px.
- **Gallery:** 3:2, about 1600×1070 px.
- **Format and weight:** WebP or JPG at quality 80, under 300 KB each.

Text (names, story chapters, Tamil lines) is plain HTML in each section.

---

## 4. Page-by-page build

| # | Section | How it works |
|---|---|---|
| 1 | **Shutter intro** | Full-screen `<canvas>` drawing a lens barrel and an 8-blade iris. Each blade is a polygon built from the hole's vertices and extended along the next side, then clipped to the barrel. While loading, the blades "breathe" and a real progress bar runs (music, fonts and the first images). Pressing Enter plays a synthesised two-curtain shutter click, then a GSAP timeline opens the iris (`expo.inOut`), flashes, scales the lens past the viewer, pulls the hero into focus (blur 18 px → 0) and staggers in the hero text. The click is required because browsers only allow audio after a user gesture. |
| 2 | **Home / hero** | Full-bleed photo with a slow CSS Ken Burns zoom, golden dust particles on canvas, and a viewfinder overlay (corner brackets, REC dot with a running timecode, exposure readout). On scroll, the photo moves in parallax and the text lifts and fades. |
| 3 | **Our Story** | Pinned section, 2.1 screens of scroll. A scrubbed timeline throws each polaroid off the stack while the chapter text cross-fades. Snaps to 3 chapters (`inertia:false`, so a quick flick can't skip one). The dots jump between chapters. |
| 4 | **Gallery** | Pinned horizontal film strip (CSS sprocket holes and edge markings). Each frame's `y`, rotation and scale follow a parabola from the screen centre every frame, giving the curved-film look and the "in focus" centre frame. Snaps frame by frame. Arrows and dots move between frames. The lightbox supports swipe, arrow keys and Esc. |
| 5 | **Wedding details** | Three independent scratch cards (Date, Time, Venue) on canvas, scratched with pointer events (mouse and touch). Reveals at 48% cleared, then a sparkle burst and a ✓. Each card also has a "tap to reveal" link. Google Calendar links for both events. |
| 6 | **RSVP** | Form with validation (attendance, name, guests, events, message). Saves to the site's database, then shows a "developing polaroid" thank-you. Returning guests see their saved reply. |
| 7 | **Wishes** | Live list of wish cards (scroll-snap carousel with arrows and dots) and a form. One wish per guest, which they can edit. |
| 8 | **Venue & Instagram** | Tap-to-load Google Map (so it doesn't slow the page), address, both timings, Directions button, the V Moments Photography Instagram card, Tamil blessing and footer. |

**Navigation**
- **Desktop:** fixed bar that turns solid after 80 px. A sliding underline marks the active section, and a "FRAME 01 / 07" counter sits bottom-left.
- **Mobile:** a full-screen numbered menu.
- **Both:** smooth scrolling to each section, with pinned sections handled correctly.

---

## 5. Music engine

- **How it plays:** the MP3 is decoded once. The intro plays once, then the section from 6.223 s to 20.919 s (16 beats at 0.918 s) loops forever.
- **The seam:** each loop is joined with a 1 s equal-power crossfade (`setValueCurveAtTime`), scheduled ahead by a 400 ms timer. The join stays within 2.6 dB, where a plain `audio.loop` jumps by 27.5 dB.
- **Behaviour:** music pauses when the tab is hidden, and the speaker button in the nav mutes and unmutes it.

---

## 6. RSVP and wishes data

This part only works while the site is hosted at the claude.ai artifact link:
- **Storage:** it uses that platform's built-in database (`rsvps/{guestId}`, `wishes/{guestId}`).
- **Who sees what:** the owner can read every RSVP, wishes are visible to everyone, and each guest can only edit their own.
- **Who can save:** only signed-in people with Contributor access or above. Relatives on a public link can't save, so they get the **WhatsApp fallback**: the button opens WhatsApp with their reply already typed (to `CONFIG.whatsapp` if set).

**If the site moves to other hosting**, the database isn't available, so every guest gets the WhatsApp flow automatically. Nothing breaks. If replies should be collected on the new host, swap in one of these:
- a Google Form or Google Sheets script (free);
- Firebase Firestore (free tier);
- a form service such as Formspree or Web3Forms.

Only the two `submit` handlers in the script need to change.

---

## 7. Performance and quality

- Animations use `transform` and `opacity` only. Scrubbed tweens are linear and smoothed with `scrub:1`.
- Canvas effects stop when off-screen (IntersectionObserver). The map and gallery images load lazily, and fonts and the hero image are preloaded.
- ScrollSmoother is on for desktop only (`smoothTouch:false`). Phones keep native scrolling.
- **Reduced motion:** no pins, parallax or particles, and all content shows at once.
- **Test pass:**
  - Puppeteer scroll-through at 3 screen sizes.
  - No console errors, no horizontal overflow.
  - Audio running, scratch cards clear, form validation fires, menu navigation lands correctly.

---

## 8. Hosting (when ready)

Any static host works: Netlify, Vercel, GitHub Pages, Cloudflare Pages, or plain cPanel.
1. Upload the whole folder with `index.html` at the root.
2. Add a WhatsApp link-preview image (`og:image`, 1200×630) once the domain is known.
3. Turn on HTTPS. It's needed for audio on iOS and for the map embed.

---

## 9. Credits and licences

- GSAP: free standard licence (GreenSock / Webflow).
- Fonts: SIL Open Font License (Google Fonts, via Fontsource).
- Placeholder art: original, drawn in code for this project.
- Music: supplied by the client for private use.
