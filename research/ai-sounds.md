# Better letter sounds (and more) with AI tools

Research note for roadmap item [#27](https://github.com/deandavis182/sound-garden/issues/27). Written 2026-12-18. The short version and the rules live in [RESEARCH.md §8](../RESEARCH.md#8-sounds-voices-and-ai-tools); this note has the detail, the recipe and the sources.

AI voice tools change every few months. Every claim about a tool, price or licence below was checked on the web on 2026-12-18 and links to its source. Check again before paying for anything.

**What was and wasn't tested.** The review page, the prepare script and the measurements of today's sounds were tested. The AI voice tools themselves were not run for this note (no accounts were available to the build), so the advice about them comes from their documentation and from reports by people who tried. The review page is how you test them on your own candidates.

## 1. The short answer

- **Text-to-speech on its own is the weakest route for letter sounds.** Given a lone letter or a lone phonetic symbol, TTS voices tend to say the letter *name*, guess, or add a vowel ("buh"). Microsoft's own answer for its Azure voices is that an isolated sound "might result in it being pronounced like the letter 'O'" and you should embed it "within a minimal context" ([Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2116545/inconsistencies-in-ipa-pronunciation-in-text-to-sp)). Others report the same: OpenAI TTS "goes completely off script" with phonetic symbols ([OpenAI forum](https://community.openai.com/t/any-idea-why-text-to-speech-hallucinate-when-using-phonetic-symbols/1276716)); a developer stitching OpenAI phoneme clips found the result "fairly… mediocre" and guessed TTS handles whole words much better than single sounds ([George Mandis, 2025](https://george.mand.is/2025/06/exploring-phonics-with-openai/)); e-learning authors say "sh" fails because "there's no vowel" and "Ahh" comes out as "uh" ([Articulate forum](https://community.articulate.com/discussions/articulate-storyline/how-to-get-text-to-speech-to-pronounce-phonetics-and-all-the-individual-letters-sounds)).
- **AI is good at the parts around the sound:** cleaning up a home recording, turning one person's recording into a consistent "studio" voice, and saying whole words.
- **Recommended route (the recipe in §6):** a grown-up records all 34 sounds in one sitting on a phone, AI clean-up removes room noise, an optional AI voice changer turns them into one chosen voice, and `tools/prepare-sound.sh` trims and levels them. Any sound that still isn't pure gets made by cutting it out of a whole word. You compare everything on `tools/sound-review.html` before anything changes in the app.

## 2. What a good phonics sound is

From RESEARCH §2.2 and design rule 2, and from how `index.html` plays sounds:

| Quality | What it means | Why |
|---|---|---|
| **Pure** | /m/ not "muh", /b/ not "buh". No vowel after a consonant. | Extra "uh" makes blending fail: "cuh-a-tuh" is not "cat" (RESEARCH §2.2). |
| **Right length** | Stretchy sounds (s a i n m o e u r f l v z sh th ng er ar or ee oo): **0.6 to 1.2 s**, steady in the middle. Bouncy sounds (t p d g c h b j w x y qu ch): **under 0.3 s**. | When a finger holds a stretchy sound the app loops the part between 30% and 72% of the clip, so that part must be steady and the clip longer than 0.3 s. A tap stops at 1.3 s. |
| **Trimmed** | Under about 30 ms of silence before the sound and 80 ms after. | Leading silence makes the slider feel late; the app plays the file as it is. |
| **Consistent** | Same voice, same mic, same distance, same session; same peak level. | Children hear the voice change as a different sound. |
| **Same format** | Mono mp3, 44.1 kHz, 96 kbps constant bitrate, peak about -2 dBFS. Named after the sound: `sounds/sh.mp3`. | That is what all 34 current files are (measured with ffprobe on 2026-12-18). |

The app needs exactly these 34 files: `s a t p i n m d g o c e u r h b f l j v w x y z qu sh ch th ng er ar or ee oo` (the `LIST` in `index.html`). `k` and `ck` play `c.mp3`; `q` plays `qu.mp3`; `ur` plays `er.mp3`. Levels 6 and 7 add `ai igh oa oo-short ow oi`, which have no file yet (the `NO_FILE` list in `index.html`): grown-ups record them in the app until files are added. A missing file falls back to the device's speaking voice for stretchy sounds and to silence for bouncy ones, so never delete a file without a replacement.

**How today's sounds measure** (on the review page, 2026-12-18): all are mono 44.1 kHz with peaks near -2.4 dBFS, bouncy sounds are short (0.06 to 0.35 s), and the checker found no added "uh". It flagged a few things the sound audit (#5) may want to look at: `e` has about 230 ms of silence at the end and `er`, `or`, `oo` about 100 ms; the held middle of `i`, `e`, `f` and `ng` changes in loudness by 10 to 35 dB, so holding them may pulse or fade; `qu` is 0.47 s long. This PR does not change any sound.

## 3. Four ways to make the sounds

| | Approach | Good for | Weak spots |
|---|---|---|---|
| **a** | **TTS with phonetic input** (respellings like "ssss", IPA/SSML phoneme tags, pronunciation dictionaries) | Long stretchy consonants written as repeats ("sssss", "mmmm", "shhhh", "zzzz") and long vowels ("eeee", "oooo") are worth a try. | Short vowels and bouncy sounds: the voice says the letter name or adds "uh". Phoneme tags are designed for whole words: ElevenLabs says its phoneme tags "only work for individual words" and work only on one model (`eleven_flash_v2`); its newer v4 takes IPA between slashes but results "can still vary by voice and phrase" ([ElevenLabs pronunciation docs](https://elevenlabs.io/docs/product/prompting/pronunciation)). Azure and Google support `<phoneme>` with IPA ([Azure](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation), [Google Chirp 3 HD](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd)), and Amazon Polly's newest "generative" voices have only "partial" support ([Polly](https://docs.aws.amazon.com/polly/latest/dg/supportedtags.html)), but none promise an isolated sound. |
| **b** | **Generate whole words, cut out the sound** | Bouncy consonants and h x qu w y: TTS says words well. Cut /p/ from the end of "tap", /t/ from "sit", /ks/ from "fox", /ch/ from "rich", or cut the consonant from the start of a word just before the vowel begins. Phoneme tags *do* help here because they apply to a whole word. | Vowels inside words last only about a tenth of a second, too short to hold. Needs careful editing by ear, and the cut must stop before any vowel. Voiced final sounds (b d g) are often swallowed at the end of English words, so cut those from the start of a word. |
| **c** | **A real person records, then AI speech-to-speech changes the voice** | Every sound, especially vowels and held sounds: a person can hold /a/ steadily and clip /b/ with no "uh". Speech-to-speech then gives a consistent chosen voice and keeps the performance. ElevenLabs Voice Changer keeps "emotional delivery and nuance", follows "rhythm, pitch and finer inflections", and keeps timing unless you raise `cadence_strength`, which "changes the duration" ([ElevenLabs Voice Changer](https://elevenlabs.io/docs/overview/capabilities/voice-changer)). | Voice changers are built for speech, not single phonemes, so a clipped /t/ might come back softened or with breath added. Not documented either way: test on the review page. Needs a quiet room and a patient grown-up. |
| **d** | **AI clean-up of a human recording** | Phone recordings in a normal room. ElevenLabs Voice Isolator "transforms audio recordings with background noise into clean, studio-quality speech" and costs 1,000 credits per minute ([docs](https://elevenlabs.io/docs/overview/capabilities/voice-isolator)); Voice Changer has a `remove_background_noise` option; Adobe Podcast Enhance Speech is another option ([plans](https://podcast.adobe.com/en/plans)). | Clean-up tools can smear very short sounds (a 60 ms /b/) or add hiss to /s/. Always compare "before" and "after" on the review page. |

### Best approach for each sound

| Sounds | First choice | Back-up |
|---|---|---|
| Short vowels **a e i o u** | **c** (person holds the vowel for about a second; voice-change if wanted) | **a** with respellings is unreliable; **b** gives clips too short to hold |
| Stretchy consonants **s f sh th v z m n l r ng** | **c** | **a** with repeated letters ("sssss"); keep only takes that pass the checks |
| Long vowels and r-vowels **ee oo er ar or** | **c** | **a** ("eeee", "oooo"); **b** from words like "see", "moon", "her", "car", "for" if long enough. These depend on accent (see §8) |
| Bouncy **t p c d g b** | **c** (person says the sound clipped and almost whispered, no vowel) | **b**: /t/ from the end of "sit", /p/ from "tap", /k/ from "back"; /b d g/ from the start of "bat", "dog", "got" cut before the vowel |
| **h j ch w y x qu** | **c** | **b**: /ch/ from "rich", /j/ from the start of "jam", /ks/ from "fox", /h/ from the breath at the start of "hat"; /w/, /y/, /kw/ from the start of "wet", "yes", "quit" cut very short |

## 4. Licence and safety checklist

Tick every line before a new voice goes into the public app.

- [ ] **Commercial and redistribution rights.** Sound Garden is free, but it is public, so use a plan that grants commercial use, and keep proof. ElevenLabs: the free plan "does not include a commercial license", needs "elevenlabs.io" or "11.ai" in the title of what you publish, and content made outside a paid plan never becomes commercial. Content made during a paid plan "can be used commercially, and indefinitely", even after you cancel, except content from Beta features, which cannot be used in production ([ElevenLabs help](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform)). The cheapest plan with a commercial licence was Starter at $6 a month (first month $1) on 2026-12-18 ([pricing](https://www.elevenlabs.io/pricing)). So: make all the files inside one paid month, with no Beta features.
- [ ] **Disclosure.** OpenAI's usage policies "require you to provide a clear disclosure to end users that the TTS voice they are hearing is AI-generated" ([OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech)). Do it whatever the tool: add a line such as "Letter sounds: AI voice made with ‹tool›" to the grown-ups box.
- [ ] **No cloned voice without consent.** Only clone or voice-change into the voice of an adult who has agreed in writing, for this use. Never clone a child's voice (yours or anyone's), a celebrity, a character or a voice from another product. OpenAI custom voices require "a speaker's consent recording" ([OpenAI](https://developers.openai.com/api/docs/guides/text-to-speech)). ElevenLabs' [use policy](https://elevenlabs.io/use-policy) has sections on "Protection of Minors", "Impersonation" and "AI Transparency"; their text could not be read automatically, so read them before you start.
- [ ] **Prefer a designed or stock voice for the app.** A voice made with a text description (ElevenLabs Voice Design gives three options per prompt, [docs](https://elevenlabs.io/docs/eleven-creative/voices/voice-design)) or a stock voice that the plan licenses keeps a real person's voice out of a public app. Voice-changing your own recording into it keeps your clean performance.
- [ ] **Credit lines.** Keep "Phonics sounds: Phonicademy (phonicademy.com)" in the grown-ups box until every Phonicademy file is replaced (CLAUDE.md). Add whatever credit the new tool requires.
- [ ] **Record where each file came from.** When the files are swapped in, the PR should add a small `sounds/SOURCES.md`: tool, plan, voice, date, and whether each sound was recorded, generated or cut from a word.
- [ ] **Copyright reality.** The US Copyright Office says prompts alone don't make AI output copyrightable ([Jan 2025](https://copyright.gov/newsnet/2025/1060.html)). For a free app that is fine, but it means others could reuse the files.
- [ ] **No children's data goes to any AI service.** Only grown-ups' recordings and text go in. Never upload recordings of the children (design rule 8).
- [ ] **Tools come and go.** OpenAI says `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` shut down on 6 January 2027 ([OpenAI](https://developers.openai.com/api/docs/guides/text-to-speech)). Files you've already made are unaffected, but don't plan a workflow around those models.

## 5. Which tool for which step (December 2026)

Any tool that does the step and passes the checklist works. These are the ones checked for this note.

| Step | Options |
|---|---|
| Clean up a recording (d) | ElevenLabs Voice Isolator; Voice Changer with `remove_background_noise`; Adobe Podcast Enhance Speech |
| Change the voice (c) | ElevenLabs Voice Changer v2 (`eleven_voice_changer_v2`, the current model; the v1 English model is deprecated) |
| Pick a voice | ElevenLabs Voice Design or a licensed stock voice |
| Say whole words to cut from (b) | ElevenLabs (phoneme tags on `eleven_flash_v2`, IPA between slashes on v4), Azure (`<phoneme alphabet="ipa">`), Google Cloud TTS (`<phoneme>` in SSML; note custom pronunciations and SSML can't be combined in one request), Amazon Polly (full phoneme support on neural voices) |
| Trim and level | `tools/prepare-sound.sh` (needs [ffmpeg](https://ffmpeg.org)), or Audacity by hand (§6 step 6) |

## 6. The recipe

About an hour for recording and an evening for picking.

1. **Decide the two things in §8** (accent, and whose voice).
2. **Set up.** A quiet room with soft furnishings (a closet of clothes works well). Phone about 20 cm from your mouth, slightly to the side so "p" and "b" don't pop. Use a voice memo app that saves .m4a or .wav, not a messaging app.
3. **Record all 34 sounds in one sitting**, same position, same energy. For each sound: say the cue word once, pause, then say the sound three times with a pause between. Stretchy sounds: hold steadily for about one second, no swell or fade. Bouncy sounds: short, clipped and almost whispered, with your mouth ready but no vowel after. Use the in-app **Record your own** screen as a guide; it lists every sound and cue word.
4. **Split into files**, one take per file, named after the sound: `sh-1.wav`, `sh-2.wav`, `b-1.wav`… (anything after the first `-` is ignored by the review page). Audacity can do this with labels and *Export Multiple*.
5. **Optional AI steps**, in this order: clean-up (d), then voice changer (c) into your chosen voice, all takes in the same session with the same settings. Keep the before files too.
6. **Prepare each pick**: `tools/prepare-sound.sh sh-2.wav sh` writes `out/sh.mp3` (mono, 44.1 kHz, trimmed, 5 ms fade in, 20 ms fade out, peak -2 dBFS, 96 kbps). Without a command line, in Audacity: *Tracks › Mix › Mix Stereo down to Mono*, select and delete the silence at both ends, *Effect › Volume and Compression › Normalize* to -2 dB, *File › Export › MP3*, 96 kbps constant, 44100 Hz. Or skip this step: attach the raw files to a GitHub issue and the daily build will run the script for you.
7. **Compare on the review page** (below). For any sound that still fails, try a different take, or make it with approach **b** and prepare it the same way.
8. **Hand over.** Copy the list from the review page into a GitHub issue, attach the chosen files, and add the issue to ROADMAP.md. The daily build then swaps the files into `sounds/`, adds `sounds/SOURCES.md`, updates the credit lines, and runs the usual checks. Replace all 34 at once if you can; a mix of two voices is harder for children than one slightly imperfect voice.

## 7. Using the review page

Open **https://sound-garden.org/tools/sound-review.html** on a computer or tablet (it is not linked from the children's app). Opened as a local file it can't fetch the current sounds by itself, so it shows a button to load them from the `sounds` folder.

1. **Add candidate files** (or drag them onto the page). Each lands under its sound by file name; several takes per sound are fine. Files with names that don't match a sound are listed so you can rename them.
2. For each sound you see the current file and each candidate with a picture of the sound wave (yellow shading marks vowel-like parts, the grey bar shows what is kept after trimming), its length, silence before and after, peak and loudness, and a list of checks: trimmed, right length, no added "uh" (for bouncy sounds), steady middle (for stretchy sounds), loud enough, and the same loudness as the current file after levelling. The checks are hints from a computer: trust your ears.
3. **▶ Tap** plays it as the app would after preparing (trimmed and levelled). **▶ Hold 2 s** plays a stretchy sound held, using the app's own looping method, so you hear any pulsing. **▶ As recorded** plays the raw file. **▶ in "ship"** blends a short word with that candidate and the current sounds for the rest.
4. **Use this** picks a candidate. Type any word in box 2 (like `ship` or `s a t`) and press **Blend with my picks** to hear your picks together; green tiles are your picks.
5. Box 3 lists your picks to copy into an issue. Picks are remembered in this browser; the audio is not stored, so add the files again after a reload. Nothing is uploaded anywhere.

## 8. Other ways AI could help, ranked by teaching value

1. **Drafting new decodable stories (high).** Children need lots of connected decodable text (RESEARCH §2.5, §5), and writing it is slow. A language model can draft stories from a list of taught sounds and heart words, but teachers report chatbots "often got them wrong", slipping in untaught patterns, and pitch text above the level asked for ([Education Week, Sept 2026](https://www.edweek.org/technology/using-ai-generated-text-in-reading-class-watch-for-these-pitfalls/2026/09)). So a draft only goes in if `soundgardenCheck()` returns `[]` and Dean reads it for meaning and fun. The daily build already works this way.
2. **Word and story narration in the same voice (medium-high).** Whole words are what TTS does well. Pre-made audio for each word, sentence and story would make "hear it blended back" sound like the letter sounds, and would work the same on every tablet (today it depends on the device's voice). It adds hundreds of small files, so it fits best with the offline item (#13). Same licence checklist and disclosure.
3. **Illustrations to replace emoji (lower).** Nicer, but pictures must never let a child read a word from the picture (design rule 6), so they add the least to reading. Image generators struggle to keep the same character across many pictures, and the output isn't copyrightable without human work. Worth doing later for the Learn-about books (#22), where pictures carry knowledge.
4. **Not recommended: AI listening to children read.** Speech recognition of young children is unreliable and would send their voices to a server, which breaks design rule 8.

## 9. What Dean needs to decide

- **Whose voice.** (1) Your own recording, cleaned up (simplest, most natural, your voice is public); (2) your recording voice-changed into a designed or stock voice (recommended: clean sounds, one consistent voice, no real person's voice in the app); or (3) fully generated (cheapest effort, least pure, needs lots of cutting).
- **Accent.** US and UK voices differ on `ar`, `or`, `er` and short `o`. This goes with the open "US or UK wording" item in ROADMAP.md.
- **Tool and plan.** If ElevenLabs, generate everything inside one paid month (Starter is enough) with no Beta features.
- **Wording of the credit and AI disclosure line** in the grown-ups box.

## Sources

All checked 2026-12-18.

- ElevenLabs. *Pronunciation* (prompting guide). https://elevenlabs.io/docs/product/prompting/pronunciation
- ElevenLabs. *Voice changer*. https://elevenlabs.io/docs/overview/capabilities/voice-changer
- ElevenLabs. *Voice isolator*. https://elevenlabs.io/docs/overview/capabilities/voice-isolator
- ElevenLabs. *Voice Design*. https://elevenlabs.io/docs/eleven-creative/voices/voice-design
- ElevenLabs. *Can I publish the content I generate on the platform?* https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
- ElevenLabs. *Pricing*. https://www.elevenlabs.io/pricing
- ElevenLabs. *Prohibited use policy*. https://elevenlabs.io/use-policy
- OpenAI. *Text to speech* guide. https://developers.openai.com/api/docs/guides/text-to-speech
- OpenAI developer forum. *Any idea why text-to-speech hallucinate when using phonetic symbols?* https://community.openai.com/t/any-idea-why-text-to-speech-hallucinate-when-using-phonetic-symbols/1276716
- Microsoft. *Pronunciation with SSML*. https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation
- Microsoft Q&A. *Inconsistencies in IPA pronunciation in text to speech*. https://learn.microsoft.com/en-us/answers/questions/2116545/inconsistencies-in-ipa-pronunciation-in-text-to-sp
- Google Cloud. *Chirp 3: HD voices*. https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd
- Amazon. *Supported SSML tags* (Amazon Polly). https://docs.aws.amazon.com/polly/latest/dg/supportedtags.html
- Adobe. *Adobe Podcast plans*. https://podcast.adobe.com/en/plans
- Mandis, G. (2025). *Exploring phonics with OpenAI*. https://george.mand.is/2025/06/exploring-phonics-with-openai/
- Articulate community. *How to get text to speech to pronounce phonetics and all the individual letter sounds*. https://community.articulate.com/discussions/articulate-storyline/how-to-get-text-to-speech-to-pronounce-phonetics-and-all-the-individual-letters-sounds
- US Copyright Office (2025). *Copyright and Artificial Intelligence, Part 2: Copyrightability* (NewsNet 1060). https://copyright.gov/newsnet/2025/1060.html
- Schwartz, S. (2026). *Using AI-generated text in reading class? Watch for these pitfalls*. Education Week. https://www.edweek.org/technology/using-ai-generated-text-in-reading-class-watch-for-these-pitfalls/2026/09
