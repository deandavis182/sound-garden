# Sound Garden roadmap

A ranked list of what to build next. The daily run builds the **top unchecked item** that is not marked *needs Dean*, merges it into the `staging` branch with its Done line, and adds it to the open staging → main pull request for Dean to review (see [CLAUDE.md](CLAUDE.md)). Each item points to the research principle in [RESEARCH.md](RESEARCH.md) that justifies it.

Rules for this list:
- Items are sized to fit one pull request (about a day of work). Split anything bigger.
- Dean can reorder, edit or delete anything. His order wins.
- Every item has a GitHub issue with goal, research reason and "done when" checks. The staging → main PR says `Closes #N` for every item it carries.
- **This list is the approval.** An item is buildable only once it is on this list in a version Dean merged into `main`, or once Dean asks for it directly. Issues labelled `roadmap` that are not listed here are drafts.
- Public suggestions only get added after Dean labels the issue `approved` (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- Keep the twins' current path (CVC words → digraphs → adjacent consonants → vowel teams) ahead of later-grade features.

Last updated: 2026-12-18 (works offline; Seedlings rhyme and syllable games; dictation, letter tracing, any family and in-app recording done; builds now go through the staging branch)

## Up next (ranked)

1. [x] **Tricky words, taught on purpose.** Turn the existing sight-word list into a short "heart word" activity: sound out the regular part, show a heart on the tricky part, then find the word. Introduce only the tricky words the next story needs. *Why:* RESEARCH §2.6, §1 (orthographic mapping). [#4](https://github.com/deandavis182/sound-garden/issues/4)
2. [x] **Pure-sound audit.** Check every built-in sound and the speech fallback (`SND`, e.g. `buh`, `kuh`, `tuh`) for an added "uh" and trim or replace them. Bouncy sounds should be short and clipped. *Why:* RESEARCH §2.2. [#5](https://github.com/deandavis182/sound-garden/issues/5)
3. [x] **Research: better letter sounds (and more) with AI tools.** Work out a tested method for making pure, consistent phonics sounds with AI voice tools, a license checklist, a recipe Dean can follow, and a small `tools/sound-review.html` page to compare candidate sounds. Also rank other AI uses (story narration, illustrations, drafting decodable stories). *Why:* pure sounds make blending work, RESEARCH §2.2. [#27](https://github.com/deandavis182/sound-garden/issues/27)
4. [x] **Level 5: adjacent consonants.** CVCC and CCVC words (frog, stop, milk, hand, crab), sentences and two new decodable stories. Teach double letters ff ll ss zz here too. Once *and*, *-s* plurals and double letters are taught, the original story lines that were simplified on 2026-12-17 (*the hat fell off*, *the van went up a hill*, *a big ship got stuck*, *munch the chips*) can come back as level 5 versions. *Why:* teaching order, RESEARCH §2.1 and §6. [#6](https://github.com/deandavis182/sound-garden/issues/6)
5. [x] **Say the word, then spell it (dictation).** A mode where the child hears a word (no picture of the spelling) and builds it from tiles, then hears it blended back. *Why:* segmenting to spell, RESEARCH §2.4; WWC strong evidence. [#7](https://github.com/deandavis182/sound-garden/issues/7)
6. [x] **Trace the letter.** Finger-trace each letter with start dots and arrows after hearing its sound. *Why:* forming letters links sounds to spelling, RESEARCH §2.4. [#20](https://github.com/deandavis182/sound-garden/issues/20)
7. [x] **Any family can use it.** Let a grown-up add, rename and remove readers, choose a starting track, and do a quick placement check (which sounds the child already knows). Today the app has three fixed readers. *Why:* public launch; mastery-based start, RESEARCH §4. [#8](https://github.com/deandavis182/sound-garden/issues/8)
8. [x] **Record sounds right in the app.** Tap Add next to a letter to record it with the microphone, and a guided walk-through that records every sound one by one, with playback and redo. File upload stays as a fallback. Requested by Dean. *Why:* pure, familiar sounds, RESEARCH §2.2; makes recording easy enough that parents do it. [#33](https://github.com/deandavis182/sound-garden/issues/33)
9. [x] **Back up and move progress.** Export and import a progress file so families don't lose progress when they change tablets. *Why:* design rule 8 keeps data on the device. [#24](https://github.com/deandavis182/sound-garden/issues/24)
10. [x] **Read it again.** After a story, offer a second read with each word lighting up as the child taps it, and count re-reads in the garden. *Why:* repeated reading builds fluency, RESEARCH §5. [#9](https://github.com/deandavis182/sound-garden/issues/9)
11. [x] **Level 6: vowel teams, part 1.** ai, ee, igh, oa, oo (long and short). Needs new sounds for ai, igh, oa. *Why:* teaching order, RESEARCH §6. [#10](https://github.com/deandavis182/sound-garden/issues/10)
12. [x] **Level 7: vowel teams, part 2.** ar, or, ur, ow, oi, er, plus stories. *Why:* teaching order. [#11](https://github.com/deandavis182/sound-garden/issues/11)
13. [x] **Grown-ups' progress page.** Per child: sounds known, tricky sounds (already computed by `tricky()`), words read, stories finished, and a plain-English "what to practise next". *Why:* mastery before moving on, RESEARCH §4. [#12](https://github.com/deandavis182/sound-garden/issues/12)
14. [x] **Alien words check.** A grown-up-led check with made-up words to see if a child is truly decoding. *Why:* RESEARCH §2. [#21](https://github.com/deandavis182/sound-garden/issues/21)
15. [x] **Works offline and installs to the home screen.** Add a web app manifest and a service worker that caches the page and sounds. *Why:* design rule 8; families with poor internet. [#13](https://github.com/deandavis182/sound-garden/issues/13)
16. [ ] **Easier to read settings.** Text size, clearer font, less motion. *Why:* public app for all children. [#23](https://github.com/deandavis182/sound-garden/issues/23)
17. [x] **Seedlings: rhyme and syllable games.** Two short listening games for pre-K: "Does it rhyme?" and "Clap the beats". *Why:* RESEARCH §3 (order of difficulty). [#14](https://github.com/deandavis182/sound-garden/issues/14)
18. [ ] **Letter names and the alphabet.** For Seedlings: "this is B, it says /b/". *Why:* letter-name knowledge predicts later reading. [#19](https://github.com/deandavis182/sound-garden/issues/19)
19. [ ] **Change a sound (word chains).** cat → hat → hot → hop, using tiles. *Why:* phoneme manipulation with letters, RESEARCH §3. [#15](https://github.com/deandavis182/sound-garden/issues/15)
20. [ ] **Story talk.** One or two "why" or "what next" questions after each story, spoken aloud, with no wrong answer. *Why:* language comprehension, RESEARCH §1 and §5. [#16](https://github.com/deandavis182/sound-garden/issues/16)
21. [ ] **Learn-about books.** Decodable fact books on animals, weather, the body. *Why:* background knowledge, RESEARCH §1 and §5. [#22](https://github.com/deandavis182/sound-garden/issues/22)
22. [ ] **Level 8: split digraphs and alternative spellings.** a-e, i-e, o-e, u-e, then ay, ea, ie, ue, ew. *Why:* RESEARCH §6. [#17](https://github.com/deandavis182/sound-garden/issues/17)
23. [ ] **Two-syllable words and endings.** -s, -ed, -ing, compound words (sunset, picnic). *Why:* morphology and multisyllable reading, RESEARCH §5–6. [#18](https://github.com/deandavis182/sound-garden/issues/18)
24. [ ] **Listen and learn.** Read-aloud stories above decoding level with word highlighting, for older kids. *Why:* vocabulary and comprehension, RESEARCH §1 and §5. [#25](https://github.com/deandavis182/sound-garden/issues/25)

## Needs Dean

These need a decision or something only Dean can do. The daily run skips them and mentions them in its PR when relevant.

- [ ] **US or UK wording.** The app mixes *mum* and *colour* (UK) with *mom* (US). Pick one default for the public version.
- [x] **A friendlier voice.** Done: the robotic MBROLA sounds were replaced with Phonicademy's free 44 Sounds Audio Pack, which allows commercial use with a credit line.
- [ ] **Make the new voice.** After #27 lands, use your AI tools with its recipe to make candidate sounds, compare them on the review page, and pick a voice. The daily run can then swap the files in and update the credit line.
- [ ] **When to teach *and*, plural *-s* and ff/ll/ss.** The app now treats all three as level 5 (adjacent consonants), so they were taken out of levels 1–4. Many UK programmes teach them earlier, alongside the first letters, because they let early stories sound natural. Dean can choose to keep them at level 5 or add a small step before it.
- [ ] **Feedback without a GitHub account.** Public feedback currently needs a free GitHub account. A simple form (for example a Google Form or a no-cost form service) could feed the same review step if Dean wants it.

## Done

- 2026-12-18: Seedlings: rhyme and syllable games (#14). Two listening games for Letter sounds readers, with pictures and no letters. "👍 Does it rhyme?": the app says two picture words and the child taps thumbs up or down; about half the pairs rhyme. "👏 Clap the beats": the app says a picture word, the child taps the big clap button once per beat, and the app claps it back part by part. A miss is never a dead end: the app says or claps the answer together and lets the child try again. Level 1 claps words of one or two beats, three-beat words come in from level 2. Both open the Seedlings lesson (beats, rhyme, then letter sounds and I spy, still about 5 minutes). Saved progress gains a small per-reader `ears` count (right first time), shown on the progress page; older saves load unchanged.

- 2026-12-18: Works offline and installs to the home screen (#13). After one visit with internet, Sound Garden opens and plays with no internet: a service worker keeps the page, the built-in sounds, the icons and the font on the tablet. The page is always fetched fresh when online, so a new version arrives on the next visit (the saved copy is used only offline), and old saved versions are cleaned up. A web app manifest and icon let it install: "📲 Add to home screen" in the grown-ups box shows the iPad steps or opens Android's install prompt, and says that on iPad the home-screen app keeps its own progress (move it with "Back up or move progress"). A home-screen app left open is refreshed when it comes back to the readers screen after an hour. Saved progress and recordings are untouched.

- 2026-12-18: Alien words check (#21). "👽 Alien words" on each Reading words reader's Grown-ups card: a grown-up-led check with 10 or 20 made-up alien names, about half from the reader's level and the rest from earlier ones, easier first. The grown-up taps "Read it" or "Not yet", and a missed word is sounded out for the child. No timer and no score for the child; the grown-up sees the result, which sounds the missed words had, and last time's result. 134 alien words across levels 1 to 7, all checked by `soundgardenCheck()`. Results are saved per reader (`alien` in saved progress) and the progress page shows the last five checks and the words not read yet; older saves load unchanged.

- 2026-12-18: Level 7: vowel teams, part 2 (#11). ar, or, ur, ow (cow), oi (coin) and er, with 35 words, 16 sentences and three stories (A storm on the farm, The owl and the coin, The fox and the thorn). ur and er are the same sound, so ur plays the er recording; the existing ar, or and er sounds are reused. Words where a team says another sound (snow, worm, warm) are kept out by `soundgardenCheck()`. No built-in recording exists yet for ow or oi: the app asks a grown-up to record them and, until then, the speaking voice says "ow" and "oy".

- 2026-12-18: Grown-ups' progress page (#12). "📈 See progress" on each reader's Grown-ups card opens a page for that child: what to practise next (2 to 4 sounds or words in plain language, tricky ones first, with ideas for away from the screen), whether they're ready to move on, sounds known out of those taught, still-tricky sounds, words read, stories finished and read again, heart words met and letters traced. Every taught sound shows as knows it, still tricky, practising or not tried yet. Works for Reading words and Letter sounds. Uses only what the app already saves: no new tracking.

- 2026-12-18: Level 6: vowel teams, part 1 (#10). ai, ee, igh, oa and oo, with long oo (moon) and short oo (book) taught as two sounds with their own picture words. 35 words, 15 sentences and three stories (The goat in the boat, Night at the zoo, The snail and the train). The team-up pot takes three letters for igh, and Sound hunt now includes the new team sounds. No built-in recording exists yet for ai, igh, oa or short oo: the app asks a grown-up to record them and, until then, the speaking voice says ai, igh and oa. `soundgardenCheck()` now treats any other vowel pair (sea, pie) as untaught.

- 2026-12-18: Read it again (#9). After a story, "🔁 Read it again" starts a second read: each word lights up as the child taps it and is said back, a stuck word can be tapped again to hear it sound by sound, and each finished page shows its picture and is read back smoothly. A re-read counts when most words were tapped; the first three re-reads of a story each day grow a flower. The story's shelf card shows "again N×" and the garden shows stories read again. No timers. Saved progress gains a per-reader `again` count and loads unchanged.

- 2026-12-18: Back up and move progress (#24). "Back up or move progress" in the grown-ups box saves a small backup file with every reader's progress (recorded letter sounds optional), or sends it with the share sheet where the tablet has one. Choosing a backup on another tablet shows what it holds and what it replaces, and asks first; the replaced progress is kept so one restore can be undone. No accounts and no server.

- 2026-12-18: Record sounds in the app (#33). Grown-ups record letter sounds with the microphone: Add/Replace records one sound, "Record all the sounds" walks through the list one at a time with play back, keep, try again and skip, and picks up at the first unrecorded sound. Takes get the same clean-up and "uh" trimming as uploads; the mic is asked for only on tap; upload stays as a fallback.

- 2026-12-18: Trace the letter (#20). New "Trace a letter" activity: hear the sound, trace the lowercase letter with a finger (start dot, arrows, one stroke at a time, forgiving for small fingers), hear the sound again, then write it freehand with no guide. All 26 letters, opened in teaching order. One trace step in the Sprouts lesson replaces one warm-up turn. Each child's saved progress now counts letters traced and written.

- 2026-12-18: Any family can use it (#8). New tablets start empty with an "Add a reader" card. Grown-ups add a reader (name, Reading words or Letter sounds, level), rename it, or remove it with a confirm step. A 2-minute sound check (hear a sound, tap the letter, four per level, stops at the first level not yet known) suggests a starting level. Saved readers and progress load unchanged; names are spoken only by on-device voices.

- 2026-12-18: Say it, spell it (#7). A dictation activity and lesson step: hear a word (or hear it slowly, sound by sound), build it from tiles that include easy-to-confuse taught sounds, hear the missing sound named after a mistake, then hear the word blended back. Uses the same review data as blending and building.

- 2026-12-18: Level 5: adjacent consonants (#6). 31 words, 14 sentences and three stories with two consonants side by side (frog, milk) and the double letters ff ll ss zz as one-sound tiles. Clusters blend sound by sound. Two story lines simplified on 2026-12-17 are back. `soundgardenCheck()` now also catches vowel teams and r-controlled vowels.

- 2026-12-18: AI sounds research (#27). New research note and RESEARCH §8 on making pure letter sounds with AI tools (record, clean up, optional voice changer, cut from words when needed), a licence checklist, a recipe, tools/prepare-sound.sh, and a grown-ups' review page at tools/sound-review.html to compare candidate sounds.

- 2026-12-18: Pure-sound audit (#5). The backup speaking voice no longer says "buh"/"tuh" (bouncy sounds stay silent if no recording can play); built-in sounds download on page open so the first tap uses them; bouncy sounds are clipped to a short burst of voice (trims the "uh" from y, qu, j, w and from grown-up recordings); *ng* plays once instead of three times. `soundgardenSounds()` lists every sound and what was trimmed.

- 2026-12-18: Heart words (#4). A new "Heart words" activity and lesson step: hear the word, see its sounds with a ❤️ on the tricky part, then find it among three words. Each heart word has a level; two at most are introduced per lesson, in the order the sentences and stories need them, and lessons pick stories whose heart words the child has met. `soundgardenCheck()` now levels heart words too.

- 2026-12-17: Decodability check. `soundgardenCheck()` lists any word, sentence, story page or story title that uses a sound or pattern (adjacent consonants, double letters) not taught by level 4. Four sentences and five stories were rewritten so it returns nothing; renamed stories keep their saved read counts.

- 2026-12-17: Research notes, roadmap, public feedback forms and the daily build routine.
