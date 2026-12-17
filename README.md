# Sound Garden

A phonics app to help kids learn to read. Tap a letter or sound to hear it, then practice blending sounds into words.

It's a single static page (`index.html`) with recorded letter sounds in `sounds/`. No build step: open `index.html` in a browser, or serve the folder from any static host.

## Hosting

This repo is set up for GitHub Pages: Settings → Pages → deploy from the `main` branch, root folder. Live at https://sound-garden.org (the `CNAME` file holds the custom domain).

## Voice license

The stretchy sounds (a, e, i, o, u, ee, oo, er, ar, or, m, n, ng, l, r) were made with the [Kokoro-82M](https://github.com/hexgrad/kokoro) neural voice `af_heart`, which is released under the Apache 2.0 license. Each one was cut from a spoken syllable and then held longer by repeating single pitch periods with a gentle, natural pitch wobble, so it doesn't buzz like a robot when a finger stays down.

The other letter sounds were made with the MBROLA `us1` voice. Its license allows free, non-commercial distribution as long as the notice in [`sounds/VOICE-LICENSE.txt`](sounds/VOICE-LICENSE.txt) stays with the files. Don't sell this app or bundle it into a paid product without permission from the voice's owner.
