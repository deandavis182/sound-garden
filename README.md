# Sound Garden

A phonics app to help kids learn to read. Tap a letter or sound to hear it, then practice blending sounds into words.

It's a single static page (`index.html`) with recorded letter sounds in `sounds/`. `sw.js`, `manifest.webmanifest` and `icons/` let it work offline and install to a tablet's home screen. No build step: open `index.html` in a browser, or serve the folder from any static host.

## Hosting

This repo is set up for GitHub Pages: Settings → Pages → deploy from the `main` branch, root folder. Live at https://sound-garden.org (the `CNAME` file holds the custom domain).

## Sound credits

Phonics sounds: Phonicademy (phonicademy.com). The letter sounds in `sounds/` come from Phonicademy's free [44 Sounds Audio Pack](https://phonicademy.com/printables/phonics-audio-pack), with only the silence trimmed off each end. Under the [Phonicademy Audio License](https://phonicademy.com/audio-license) they may be used in this app as long as the credit above stays visible (it's on the app's home screen, in the grown-ups box). Don't share or reuse the files on their own: anyone who wants the pack should download it from Phonicademy.

## How it grows

- [RESEARCH.md](RESEARCH.md): how children learn to read, and the design rules that follow.
- [ROADMAP.md](ROADMAP.md): what gets built next, in order.
- [CONTRIBUTING.md](CONTRIBUTING.md): send an idea or report a problem. Suggestions are reviewed before anything is built.

A daily automated run takes the top roadmap item, builds it and opens a pull request. Nothing goes live until the maintainer merges it.
