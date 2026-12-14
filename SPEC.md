GOAL:    The viewer understands that code, paused frame by frame, becomes a video — and feels they could do it themselves with HyperFrames.

OUTPUT:  HyperFrames, 1080 x 1920 (9:16 vertical), 30 fps.

TIME:    40 s x 30 fps = 1200 frames. Music ~160 BPM -> ~113 frames per beat (~3.8 s per beat). Vertical beats: shots of 1-2 s, a new beat every 2-4 s.

LOOK:    ground: warm paper #F5EFE6, 2% grain; ink: deep navy #1A1F2E; accent: terracotta #C94F34 — one highlighted word per shot, the payoff frame, the end card.
         display face: Inter 900, 173 px (9% of frame height), tracking -2%; body: Inter 400/700, 28 px (2.6% of short side).
         medium: code-as-paper — each file is a sheet of paper on a desk, code printed in ink, the camera tours the desk; objects have bright edges and mounts so they read without labels.
         light: key from upper left, rim from behind, 6% vignette, soft shadow offset 4 px, blur 8 px, opacity 25%.

OBJECTS: phone (black glass, bright edge, renders the finished MP4 on its screen); code files (sheets of paper, file name at top, printed code); timeline playhead (thin scrubber line hunting back and forth); render frame (single frozen frame sliding out of the screen); MP4 thumbnail.

MOTION:  enter: expo.out / power4.out (arrive slow, land slow tail); camera move: power2.inOut; exit: power3.in (40-50% of entrance).
         spring damping 0.75 (premium) for desk items landing; never bounce opacity or colour.
         durations: enter 0.35 s, exit 0.2 s, word stagger 90 ms, letter stagger within a word 1 frame.
         beat grid: 113 frames per beat, computed from index, never accumulated by addition.
         cuts at the fastest frame of a move; next element starts when previous is 30-50% done.
         titles: land dead still; hold 0.5 s + 0.3 s a word; last line at least 2 s.

SHOTS:   0-96 (0-3.2 s) hook: finished MP4 playing on phone lying on desk; phone fills 40%+ of frame height; frame 0 is the thumbnail, never black, never a logo.
         96-240 (3.2-8 s) tension: playhead scrubs back and forth over a static frame — the old way guessing keyframes; nothing settles.
         240-336 (8-11.2 s) reveal: title lands, "Code, paused, becomes video", one line, ~10 words, holds still.
         336-816 (11.2-27.2 s) proof: code file sheet opens like a blueprint -> GSAP tween freezes mid-air -> render bakes each paused frame -> MP4 slides out of the screen; one hero move per shot, rest still.
         816-1056 (27.2-35.2 s) payoff: MP4 playing on phone, moving inside the frame; biggest visual moment, once, 60-80% in; 0.3-0.75 s hold before it.
         1056-1152 (35.2-38.4 s) claim: one line, "Write it once. Play it forever." accent on "forever", holds at least 2 s.
         1152-1200 (38.4-40 s) end card: HyperFrames mark carried in and typed, name + call to action, holds 2-3 s.

BANNED:  black/dark navy void with small floating UI; glow, bloom, neon, lens flares, floating particles; purple/blue or mesh gradients, glass cards; cream-paper-serif-mono-label with numbered pills; everything centred; everything fading and sliding up at once; text moving while read; titles drifting after landing; corner labels, frame borders, HUD decoration; three cards in a row, KPI grids; logo docked in a corner; slow creeping scale on titles; bounce on UI; click rings; every scene entering the same way.

QA:      frame 0 — phone playing MP4, thumbnail-worthy; frame 192 — playhead mid-scrub (tension peak); frame 480 — code file fully open, readable; frame 720 — render bake, frozen frame mid-air; frame 960 — payoff MP4 moving on phone; frame 1180 — end card readable, CTA present.
