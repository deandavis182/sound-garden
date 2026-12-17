# Sound Garden roadmap

A ranked list of what to build next. The daily run builds the **top unchecked item** that is not marked *needs Dean*, opens one pull request, and moves the item to **Done** once Dean merges it. Each item points to the research principle in [RESEARCH.md](RESEARCH.md) that justifies it.

Rules for this list:
- Items are sized to fit one pull request (about a day of work). Split anything bigger.
- Dean can reorder, edit or delete anything. His order wins.
- Public suggestions only get added after Dean labels the issue `approved` (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- Keep the twins' current path (CVC words → digraphs → adjacent consonants → vowel teams) ahead of later-grade features.

Last updated: 2026-12-17

## Up next (ranked)

1. [ ] **Decodability check for stories and sentences.** Some current stories use patterns not yet taught (for example *stuck*, *fell*, *hill*, *went*, *help*, *cross*: adjacent consonants and double letters). Add a check that flags any word using an untaught pattern, then fix or re-level those pages. *Why:* RESEARCH §2.5 and design rule 1.
2. [ ] **Tricky words, taught on purpose.** Turn the existing sight-word list into a short "heart word" activity: sound out the regular part, show a heart on the tricky part, then find the word. Introduce only the tricky words the next story needs. *Why:* RESEARCH §2.6, §1 (orthographic mapping).
3. [ ] **Pure-sound audit.** Check every built-in sound and the speech fallback (`SND`, e.g. `buh`, `kuh`, `tuh`) for an added "uh" and trim or replace them. Bouncy sounds should be short and clipped. *Why:* RESEARCH §2.2.
4. [ ] **Level 5: adjacent consonants.** CVCC and CCVC words (frog, stop, milk, hand, crab), sentences and two new decodable stories. Teach double letters ff ll ss zz here too. *Why:* teaching order, RESEARCH §2.1 and §6.
5. [ ] **Say the word, then spell it (dictation).** A mode where the child hears a word (no picture of the spelling) and builds it from tiles, then hears it blended back. *Why:* segmenting to spell, RESEARCH §2.4; WWC strong evidence.
6. [ ] **Any family can use it.** Let a grown-up add, rename and remove readers, choose a starting track, and do a quick placement check (which sounds the child already knows). Today the app has three fixed readers. *Why:* public launch; mastery-based start, RESEARCH §4.
7. [ ] **Read it again.** After a story, offer a second read with each word lighting up as the child taps it, and count re-reads in the garden. *Why:* repeated reading builds fluency, RESEARCH §5.
8. [ ] **Level 6: vowel teams, part 1.** ai, ee, igh, oa, oo (long and short). Needs new sounds for ai, igh, oa. *Why:* teaching order, RESEARCH §6.
9. [ ] **Level 7: vowel teams, part 2.** ar, or, ur, ow, oi, er, plus stories. *Why:* teaching order.
10. [ ] **Grown-ups' progress page.** Per child: sounds known, tricky sounds (already computed by `tricky()`), words read, stories finished, and a plain-English "what to practise next". *Why:* mastery before moving on, RESEARCH §4.
11. [ ] **Works offline and installs to the home screen.** Add a web app manifest and a service worker that caches the page and sounds. *Why:* design rule 8; families with poor internet.
12. [ ] **Seedlings: rhyme and syllable games.** Two short listening games for pre-K: "Does it rhyme?" and "Clap the beats". *Why:* RESEARCH §3 (order of difficulty).
13. [ ] **Change a sound (word chains).** cat → hat → hot → hop, using tiles. *Why:* phoneme manipulation with letters, RESEARCH §3.
14. [ ] **Story talk.** One or two "why" or "what next" questions after each story, spoken aloud, with no wrong answer. *Why:* language comprehension, RESEARCH §1 and §5.
15. [ ] **Level 8: split digraphs and alternative spellings.** a-e, i-e, o-e, u-e, then ay, ea, ie, ue, ew. *Why:* RESEARCH §6.
16. [ ] **Two-syllable words and endings.** -s, -ed, -ing, compound words (sunset, picnic). *Why:* morphology and multisyllable reading, RESEARCH §5–6.

## Needs Dean

These need a decision or something only Dean can do. The daily run skips them and mentions them in its PR when relevant.

- [ ] **US or UK wording.** The app mixes *mum* and *colour* (UK) with *mom* (US). Pick one default for the public version.
- [ ] **A friendlier voice.** The built-in sounds are a synthetic MBROLA voice whose license allows free, non-commercial use only. Recording a real voice (Dean's own, released as CC0) would sound better and remove the license limit. The app already has a "Record your own" screen that could be used to make the files.
- [ ] **Feedback without a GitHub account.** Public feedback currently needs a free GitHub account. A simple form (for example a Google Form or a no-cost form service) could feed the same review step if Dean wants it.

## Done

- 2026-12-17: Research notes, roadmap, public feedback forms and the daily build routine.
