# Sound Garden

A phonics app to help kids learn to read. Tap a letter or sound to hear it, then practice blending sounds into words.

It's a single static page (`index.html`) with recorded letter sounds in `sounds/`. No build step: open `index.html` in a browser, or serve the folder from any static host.

## Hosting

This repo is set up for GitHub Pages: Settings → Pages → deploy from the `main` branch, root folder. Live at https://sound-garden.org (the `CNAME` file holds the custom domain).

## Voice license

The letter sounds were made with the MBROLA `us1` voice. Its license allows free, non-commercial distribution as long as the notice in [`sounds/VOICE-LICENSE.txt`](sounds/VOICE-LICENSE.txt) stays with the files. Don't sell this app or bundle it into a paid product without permission from the voice's owner.

## How it grows

- [RESEARCH.md](RESEARCH.md): how children learn to read, and the design rules that follow.
- [ROADMAP.md](ROADMAP.md): what gets built next, in order.
- [CONTRIBUTING.md](CONTRIBUTING.md): send an idea or report a problem. Suggestions are reviewed before anything is built.

A daily automated run takes the top roadmap item, builds it and opens a pull request. Nothing goes live until the maintainer merges it.
