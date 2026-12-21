# Where the voice comes from

Everything Sound Garden says aloud (prompts, praise, words, sentences, stories, questions) is a ready-made clip in
this folder. The letter sounds are separate (`sounds/`, from Phonicademy).

| | |
|---|---|
| Tool | [Kokoro](https://github.com/hexgrad/kokoro) v1.0 (82M), an open-weight text-to-speech model, run offline with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) 0.6.1 |
| Voice | `af_heart` (American English, female), a stock voice that ships with the model. It is not a clone of any real person. |
| Pronunciation | [misaki](https://github.com/hexgrad/misaki) 0.9.4 (US English) turns text into phonemes. Every word a child reads is checked against its phonics sounds, and words misaki doesn't know (made-up syllables) are said from their sounds. See `tools/make-voice.py`. |
| Licences | Kokoro model and voices: Apache 2.0. misaki: Apache 2.0. kokoro-onnx: MIT. No account, plan or payment; commercial use allowed. |
| Made | 2026-12-21, speed 0.9, mono mp3 24 kHz 40 kbps |
| Disclosure | The grown-ups box says the voice is an AI voice (RESEARCH §8, rule 2). |

Files are named by a hash of the text they say (`vHash` in `index.html`); `index.json` lists them. To remake them
after changing anything the app says, see the top of `tools/make-voice.py`.
