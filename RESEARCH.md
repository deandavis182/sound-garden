# How children learn to read: the research behind Sound Garden

This file is the authority for teaching decisions in Sound Garden. Every lesson, level and feature should trace back to a principle here. When a principle changes or a new one is added, cite the source and note the date.

Last reviewed: 2026-12-18

## 1. The big picture

**The Simple View of Reading** (Gough & Tunmer, 1986): reading comprehension = word recognition × language comprehension. If either is zero, reading is zero. A beginner's main bottleneck is word recognition, so early lessons focus on decoding, while stories, talk and vocabulary build the language side.

**Scarborough's Reading Rope** (2001) splits this further. Word recognition = phonological awareness + decoding + sight recognition. Language comprehension = background knowledge, vocabulary, language structures, verbal reasoning, literacy knowledge. The strands become more automatic and more tightly woven with practice.

**Ehri's phases of word reading** (Ehri, 2005, 2014): pre-alphabetic (guesses from pictures and shapes) → partial alphabetic (uses some letters) → full alphabetic (decodes every letter-sound) → consolidated alphabetic (reads chunks like -ing, -ack). Words become "sight words" (read instantly) through **orthographic mapping**: the child connects each sound in a word to its letters. Sight words are therefore *built by decoding*, not by memorising word shapes.

What this means for the app:
- Teach every word by its sounds first. Instant recognition comes from successful decoding repeated a few times.
- Pictures support meaning but must never be the way a child "reads" a word in a reading task (no guessing from pictures).

## 2. Systematic synthetic phonics

**Evidence.** The US National Reading Panel (2000) meta-analysis found systematic phonics instruction produced significant gains in reading, with the largest effects when started in kindergarten and first grade. The UK Rose Review (2006) recommended systematic synthetic phonics as the first strategy, and it is now required in English schools. The IES/What Works Clearinghouse practice guide *Foundational Skills to Support Reading for Understanding in K–3* (2016) rates two recommendations as **strong evidence**: (a) build awareness of sounds in speech and link them to letters, and (b) teach decoding, word analysis, and writing and recognising words. The Education Endowment Foundation rates phonics as high impact for low cost.

**Principles we follow** (taken from the UK DfE core criteria for validated phonics programmes):
1. **A clear teaching order.** Start with a small set of high-use letters that make many words straight away (s a t p i n), then add letters, digraphs (sh ch th ng ck), adjacent consonants (CVCC, CCVC), long vowel teams, then alternative spellings.
2. **Pure sounds.** Say /s/ not "suh", /m/ not "muh". Stretchy sounds (s, m, f, l, n, r, v, z, sh, th and all vowels) can be held. Bouncy sounds (b, d, g, p, t, k) should be clipped short with no added "uh". Extra "uh" makes blending harder ("cuh-a-tuh" does not sound like "cat").
3. **Blending to read** (all-through-the-word, left to right). Continuous blending ("ssssaaaat") is easier for beginners than segmented blending.
4. **Segmenting to spell.** Spelling is the reverse of blending, and practising both helps both. Building or writing words from sounds (encoding) is a core part of the lesson, not an extra.

   *How Sound Garden does it.* In "Say it, spell it" the child hears a word and builds it from letter tiles in sound boxes, one box per sound (Elkonin boxes, a widely used way to make segmenting concrete; Reading Rockets, UFLI). Encoding instruction like this improved both spelling and reading for beginning and at-risk readers in a best-evidence synthesis (Weiser & Mathes, 2011). The picture gives meaning only. Distractor tiles are taught sounds that are easy to confuse with the word's sounds, and a tile with the same sound as one in the word (c/k/ck) is never offered, because choosing between spellings of one sound is a later skill. A mistake gets the missing sound named straight away (§4).

   *Forming letters by hand.* Writing letters helps children learn them. Kindergartners who learned new letters by handwriting (copying or tracing) named and wrote them more accurately than those who learned by typing (Ibaibarriaga, Acha & Perea, 2025). In an fMRI study, 5-year-olds who printed letters freehand later showed reading-related brain activity when seeing letters, while those who traced or typed them did not (James & Engelhardt, 2012), which suggests the varied, self-made shapes of free writing matter. A tablet stylus did not beat pencil and paper in kindergarten literacy training (Mayer et al., 2020). Sound Garden therefore uses tracing (start dot, arrows) as a scaffold, follows it with freehand writing with no guide, and doesn't replace pencil and paper.

5. **Decodable text.** Early books should use only the letter-sounds already taught plus a handful of taught tricky words. Children should read at about 90–95% accuracy or higher. Guessing from pictures or context ("three-cueing") is not taught. Decodable texts are written so that a very large share of the words use only the letter-sound links already taught, with a few taught high-frequency words to make the text make sense (NSW Department of Education, *Decodable texts*). In Sound Garden we hold this at 100%: every word is decodable at its level or is a listed tricky word.

   *What counts as "taught".* A word is only decodable if both its sounds **and** its spelling pattern have been taught. Two consonant sounds side by side (CVCC *went*, *help*; CCVC *stuck*, *swim*) are their own later step in synthetic phonics programmes (Letters and Sounds Phase 4), so a child who knows every single sound in *stuck* may still not be ready to read it. Sound Garden also places double letters (ff ll ss zz) and the plural *-s* ending (*bugs*, *nuts*) with adjacent consonants at level 5. The in-app check `soundgardenCheck()` enforces this.

   *Adjacent consonants, sound by sound.* At level 5 each consonant in a cluster stays its own sound: *frog* is blended f-r-o-g, not "fr"-o-g. In synthetic phonics, blends do not need to be taught as separate units; children work through each letter-sound from left to right, and Moats (2010) advises that blends should not be described as one sound (summarised by Five from Five). The double letters ff, ll, ss and zz are different: they are two letters for one sound (*h-i-ll* is three sounds), and Letters and Sounds teaches ff, ll and ss as graphemes of their own (Oxford Owl). Sound Garden shows them as one tile. Plural *-s* words in the app use the /s/ sound (*cats*, *ducks*) so that blending the letters gives the real word.

   *Vowel teams (level 6).* Letters and Sounds teaches ai, ee, igh, oa and oo in Phase 3, each as one sound written with two or three letters (igh is a trigraph), and teaches oo twice: long as in *moon* and short as in *book* (DfES, 2007; Oxford Owl). Sound Garden follows that: each team is one tile and one sound when blending and spelling, long and short oo are separate sounds with their own picture words, and a word only uses short oo where both US and UK speakers say it short (book, look, foot). Any other vowel pair (sea, pie, boy) is an untaught team until a later level.

   *Vowel teams, part 2 (level 7).* Letters and Sounds Phase 3 goes on to ar, or, ur, ow, oi and er (with ear, air and ure), again one sound per grapheme (DfES, 2007; Oxford Owl). Sound Garden teaches ar, or, ur, ow, oi and er at level 7, each one tile and one sound. ur and er spell the same sound (*fur*, *her*), so they play one recording, and a spelling task never offers both as choices: choosing between spellings of one sound is a later skill (§2.4). ow is taught as in *cow*; its other sound (*snow*) is an alternative pronunciation that Letters and Sounds leaves to Phase 5, so words like *snow*, *worm* (or saying "er") and *warm* (ar saying "or") are treated as untaught. Only one-syllable words are used, so the final *er* of words like *letter* (which says "uh") does not appear.

6. **Tricky (irregular) words** such as *the, to, was, said* are taught explicitly: sound out the regular parts and mark the "heart" part that must be learned by heart (Kilpatrick's heart word approach, based on orthographic mapping). Introduce only a few at a time and only when the stories need them.

   *How Sound Garden does it.* Most common irregular words have only one or two letters that don't follow the expected sounds, so the child decodes the rest and learns just those letters "by heart" (UFLI Foundations). A word can be **permanently** irregular (the spelling is unique to it or a very few words, like the *e* in *the* or *o* in *of*) or **temporarily** irregular (the child has not yet been taught that sound, like *th* before level 4). The app marks both with a heart, and a temporary heart disappears once the sound is taught. The routine follows UFLI: say the word, sound out the regular parts, point out the heart part, then practise recognising it. Farrell, Hunter and Osenga (Reading Rockets) fold "2 or 3" irregular words into a phonics lesson and check them by having the child find the word in a list and in text; Sound Garden introduces at most two per lesson, just before the first sentence or story that needs them, and reviews missed ones more often. UFLI notes many children remember an irregular word after 1–4 exposures, while a struggling reader may need 20 or more, which is why heart words keep coming back in review.
7. **Daily, short, fast-paced sessions** with lots of practice and review. About 10–20 minutes for young children.

## 3. Phonemic awareness

Phonemic awareness means hearing and playing with the separate sounds in spoken words. The National Reading Panel found it has the most effect when it is taught **with letters** and focuses on one or two skills (blending and segmenting) rather than many. Short sessions work best; the panel's effective programmes used under 20 hours in total.

Order of difficulty, roughly: rhyme and syllables (pre-K) → first sound → blending sounds → segmenting sounds → changing sounds (cat → hat → hot).

For pre-K (our "Seedlings" track): rhyme, syllable clapping, first-sound "I spy" and letter-sound cards with pictures are appropriate. Formal decoding can wait until the child knows a few letter-sounds and can hear first sounds.

*Rhyme and beats for the youngest (Seedlings).* Children can hear and play with syllables before onsets and rimes (the rhyming part), and both before single phonemes; and they can tell whether words sound alike before they can change sounds in words (Anthony & Francis, 2005, from studies of 2- to 8-year-olds). Rhyme recognition and clapping syllables are typically secure for 80 to 90% of children only by about age 5 (Moats & Tolman, 2009, summarised by Reading Rockets), so for a 2 or 3 year old these are play, not a test. Clapping once for each syllable of a spoken word is the standard activity (Walker, Reading Rockets, *Feel the beat*).

  *How the app does it.* "Does it rhyme?" says two picture words and the child taps thumbs up or down (a yes/no judgement, the easiest form, rather than producing a rhyme). "Clap the beats" says a picture word, the child taps once per beat, and the app claps it back part by part. Both use pictures only, no letters; a miss gets the answer straight away (said again, or clapped together) and another go (§4), with no timer or loss (design rule 7). Level 1 uses one- and two-beat words, three beats from level 2. The two games start the Seedlings lesson, before the letter-sound games, following this order of difficulty. The grown-ups' page shows how often the first answer was right, with a note that this is still developing at this age.

*Letter names and the alphabet (Seedlings).* Alphabet knowledge, meaning the names and sounds of printed letters, is one of six early skills with medium to large predictive links to later decoding, reading and spelling, and the link holds when IQ and family income are taken into account (National Early Literacy Panel, 2008). Code-focused teaching that included letter names or sounds strengthened the effect of phonological awareness training (same report). Many letter names hold their sound (B, F), and children learn the sounds of those letters more easily (Piasta, Purpura & Wagner, 2010, citing Treiman et al., 1998, and others). In a randomised trial with preschoolers, teaching each letter's name together with its sound gave more letter-sound learning than a numbers control and more letter-name learning than sounds alone (Piasta, Purpura & Wagner, 2010). A meta-analysis found alphabet teaching on its own transfers little to reading, so names support the sound work rather than replace it (Piasta & Wagner, 2010).

  *How the app does it.* For Seedlings only: "🎵 ABC" shows a big card split in two, the letter's name (B b, in purple) on one side and its sound and picture (red b, ⚽) on the other, so the name and the sound are never mixed. Tapping a letter says "This is B", then "it says /b/, ball". A sound is played only for letters on the child's cards; other letters get just their name (design rule 4). "Say the ABC" says the 26 names in the rhythm of the alphabet song, lighting each letter. Letter sound cards gain a "Names and sounds" view with the same two parts. Sound-only remains the default, and Reading words (Sprouts) stays sound-first with no letter names, because blending needs sounds, not names. A picture word never matches a letter's name (b is *ball*, not *bee*).
*Changing sounds with letters (word chains).* Changing one sound to make a new word (cat → hat → hot) is the last step in §3's order, and the National Reading Panel's finding that phonemic awareness works best when taught with letters points to doing it with letter tiles rather than by ear alone. In the Word Building intervention, children made a chain of words by changing one letter at a time; because consecutive words differ in only one position, the child has to look at every letter, the middle vowel included, instead of guessing from the first letter. Poor readers aged 7 to 10 who had 20 sessions improved in decoding, reading comprehension and phonological awareness compared with children who waited (McCandliss, Beck, Sandak & Perfetti, 2003).

  *How the app does it ("Change a sound").* The child sees a word in tiles, hears the next word, taps the sound that changes, and picks the new sound from four taught tiles (the old sound and easy-to-mix-up sounds among them). Each link changes exactly one sound and keeps the same number of sounds; first, middle and last positions all come up. A wrong tap gets an answer straight away ("that sound stays", or the needed sound is named) and two misses light up the answer (§4). After a correct change the changed tile is highlighted and the new word is blended back. Chains are cut at their first word above the reader's level (design rule 1), and `soundgardenCheck()` checks every link. A short chain (two changes) is one lesson step, after Say it, spell it, since segmenting comes before changing sounds.

## 4. Practice, review and motivation

- **Spaced and retrieval practice** (Dunlosky et al., 2013; Cepeda et al., 2006): spreading practice over days and making the child *recall* (not just look at) a sound or word is more effective than cramming. The app's weighted review (missed items return more often) applies this.
- **Cumulative review.** Each lesson mixes new items with older ones, so earlier sounds are not forgotten.
- **Mastery before moving on.** Move to the next set of sounds when the current set is mostly accurate, not just after a fixed amount of time.
- **Placement.** Start each child at the first set of sounds they don't yet know securely. Structured programmes place children by testing set by set and stopping once the child starts missing (UFLI Foundations Assessment, 2025). A short, well-chosen sample of letters gives a reliable estimate of what a child knows (Tortorelli, Bowles & Skibbe, 2017), so a placement check can stay a few minutes long. A grown-up makes the final call.
- **Checking real decoding.** Made-up words (pseudowords) give a purer look at decoding, because a child can't have memorised them (Shanahan, *Which should we use, nonsense word tests or word ID tests?*). England's Year 1 phonics screening check mixes real words with pseudowords, shows each pseudoword with a picture of an imaginary creature so the child doesn't try to turn it into a real word, puts simpler patterns first, and has had an expected standard of 32 of 40 (DfE, *Structure and content of the check*; Oxford Owl). Shanahan's cautions: use only patterns already taught, tell the child the words aren't real, don't time it, and don't drill the test words.
  - *How the app does it ("Alien words"):* a grown-up starts it from the Grown-ups card, never from a lesson. 10 or 20 made-up alien names, about half from the reader's newest level and the rest from earlier levels, easier levels first. Every word uses only sounds and patterns taught at its level, isn't a real word and doesn't sound like one; `soundgardenCheck()` checks the level and that the app never uses the word as a real word. The grown-up taps "Read it" or "Not yet"; a missed word is sounded out straight away (immediate feedback, below). No timer and no score for the child. 80% or more is read as "sounding out well at this level", echoing the screening check's 32 of 40. Results are saved per reader and shown on the grown-ups' progress page.
- **Showing mastery to grown-ups.** The grown-ups' progress page counts a sound as known once the child has got it right at least 3 times and about 80% of the time or better (right at least 4 times as often as missed), and "still tricky" uses the app's review rule (missed twice or more, and more than half as often as got right). It names 2 to 4 things to practise next, tricky sounds and missed words first, then sounds from earlier levels that aren't secure yet, so a grown-up can see when the current set is mostly accurate before moving on. The level still opens by flowers; the grown-up decides whether to hold back or move up.
- **Immediate, specific feedback.** Say the correct sound or word right away after a mistake, then let the child try again.
- **Motivation.** Low-pressure rewards (flowers) that track effort and reading volume are fine. Avoid timers and pressure for beginners.

## 5. Fluency and comprehension (grades 1 and up)

- **Fluency** (accuracy, rate, expression) grows from **repeated reading** of decodable and then wider text, with feedback (NRP 2000). Re-reading a story two or three times is valuable, not boring.
  - *How the app does it ("Read it again"):* after a story the child can read it again, tapping each word as they read it. The app says each tapped word back (a model and quick feedback), a word the child is stuck on can be tapped again to hear it sound by sound, and each finished page is read back as one smooth sentence. A meta-analysis of repeated reading found the biggest gains when a model and corrective feedback are part of it, and when the text is read about three to four times, so the first three re-reads of a story each day grow a flower and later ones are still counted (Therrien 2004). No timers: rate is not measured for young children (design rule 7).
- **Connected text every day** (WWC 2016, moderate evidence).
- **Vocabulary and language** (WWC 2016, minimal evidence but strong theoretical support): talking about stories, asking "why" questions and teaching word meanings builds the language comprehension side of the Simple View.
  - *How the app does it ("Story talk"):* after each story's picture question (a recall question), the app asks one or two open questions aloud for a grown-up and child to talk about: a "why" question that asks the child to explain or infer, and a "what next" or "what about you" question that asks them to predict or link the story to their own life. These are dialogic reading's open-ended and distancing prompts; the grown-up's part (listen, then expand on what the child said and ask again) is the PEER sequence (Whitehurst, Reading Rockets). The WWC found dialogic reading has positive effects on preschoolers' oral language (WWC, *Dialogic Reading* intervention report, 2007). For K–3, the comprehension practice guide recommends higher-order "Why did…?" and "What do you think…?" questions over recall, with follow-ups such as "What makes you say that?" (minimal evidence, Shanahan et al., 2010), and lists predicting and drawing inferences among the strategies with strong evidence. So there is no right answer, nothing is scored or saved, and the child's voice is never recorded (design rule 8). The questions are spoken to the child, not read by them, so like the picture question they are not held to design rule 1.
- **Morphology** (prefixes, suffixes, roots) helps from about grade 2, both for spelling and for meaning.
- **Knowledge building** (topics like animals, weather, space) supports comprehension later on.

## 6. What a pre-K to grade 5 path looks like

| Stage | Typical age | Focus | Sound Garden today |
|---|---|---|---|
| Pre-reader | 2–4 | Listening, rhyme, syllables, first sounds, letter-sound cards | Seedlings track |
| Early alphabetic | 4–6 | Single letter-sounds, blending CVC words, first decodable sentences | Sprouts levels 1–3 |
| Digraphs | 5–6 | sh ch th ng ck, qu, first tricky words | Sprouts level 4 |
| Adjacent consonants | 5–6 | CVCC and CCVC (frog, milk, stamp) | Sprouts level 5 |
| Vowel teams | 5–7 | ai ee igh oa oo ar or ur ow oi er | Sprouts level 6 (ai ee igh oa oo) and level 7 (ar or ur ow oi er) |
| Alternative spellings | 6–7 | a-e, i-e, ay, ea, ie, ue, ew, ph... | Not yet |
| Multisyllable and morphology | 7–9 | Syllable types, suffixes (-ed, -ing), prefixes | Not yet |
| Fluent reading | 7–11 | Repeated reading, comprehension, vocabulary, knowledge | Not yet |

## 7. Design rules for the app

These follow from the research above. A change that breaks one needs a good reason written in the PR.

1. Reading tasks only use sounds the child has been taught, plus taught tricky words. A word list or story that breaks this is a bug.
2. Built-in sounds are pure (no added "uh"). Stretchy sounds can be held; bouncy sounds are short.
3. Every new sound gets practice in all four directions: hear → find, see → say, blend to read, segment to build.
4. New content goes into the existing teaching order; never skip ahead.
5. Keep a lesson to about 10 minutes, mixing new and review items.
6. Pictures support meaning and check comprehension, but are not shown in a way that lets the child read the word from the picture alone.
7. No timers or loss states for children under 7.
8. Works offline-ish, with no accounts, no ads and no tracking. Progress stays on the device.

**How rule 8 is met (offline and home screen).** After one visit with internet, a service worker (`sw.js`) keeps the page, the built-in sounds, the icons and the font on the tablet, so the app opens and plays in airplane mode. Because new versions ship often, the page is always fetched fresh when the internet is on and the saved copy is used only offline (or after 4 seconds on a very slow line); sounds are refreshed in the background, and old saved versions are deleted. On iPad and iPhone (iOS/iPadOS 26), any site added with Share → Add to Home Screen opens as a web app by default, and manifest icons are used (heise, 2025; Firt, 2026). A home-screen app on iPad keeps **its own storage, separate from Safari**, so progress made in Safari does not appear in it: grown-ups move it with "Back up or move progress" (Firt, 2026; WebKit bug 181849). WebKit grants persistent storage more readily to home-screen web apps, so the app asks for it there (WebKit, *Updates to Storage Policy*). The sound files are saved only in the app's own cache, never offered on their own (Phonicademy licence).

*Easier to read settings.* A public app has to work for children who find small, crowded or moving text hard. A grown-up can change, per tablet: text size (instructions, buttons and grown-up text; the letters and words children read are already large), the letter font, the space between letters, and motion. What the evidence supports:
- **Bigger text.** Children aged 7 to 9 read sentences about 9% faster in larger print, and scored about 4 months higher in reading age when a test's print was kept large instead of shrinking (Wilkins, Cleave, Grayson & Wilson, 2009).
- **More space between letters.** Extra-large letter spacing improved dyslexic children's text reading straight away, with no training, by easing crowding (Zorzi et al., 2012). The app's "More space" adds 0.12 em between letters and more between words; single-sound tiles are left alone because they are already apart.
- **No "dyslexia font".** Special dyslexia fonts (OpenDyslexic, Dyslexie) don't improve children's reading speed or accuracy (Wery & Diliberto, 2017; Kuster et al., 2018; meta-analysis by Azzarello et al., 2026), so none is offered. Both fonts offered, Andika (SIL, designed for beginning readers) and Playpen Sans (a hand-written look), show the one-storey **a** and **g** children learn to write and **b d p q** with different shapes (checked by rendering them, 2026-12-18).
- **Less motion.** Movement that isn't needed can distract or make some people unwell; WCAG 2.3.3 asks that it can be turned off, and the app also follows the device's reduce-motion setting (W3C, *Understanding SC 2.3.3*). Turning motion off removes bouncing, pulsing and flying petals but no information: every cue still has its text or colour.

## 8. Sounds, voices and AI tools

Sound quality is teaching quality: blending only works if each sound is pure (§2.2). The full method, licence checklist, recipe and sources are in [research/ai-sounds.md](research/ai-sounds.md); these are the rules.

**What a good built-in sound is.** Pure (no "uh" after a consonant). Stretchy sounds last 0.6 to 1.2 s with a steady middle, because the app loops the middle of the clip while a finger holds it; bouncy sounds last under 0.3 s. Under about 30 ms of silence before the sound and 80 ms after. One voice, one mic and one session for the whole set. Mono mp3, 44.1 kHz, 96 kbps, peak about -2 dBFS, named after the sound (`sounds/sh.mp3`). `tools/prepare-sound.sh` makes this format and `tools/sound-review.html` checks it.

**What AI is and isn't good at here.** Text-to-speech is unreliable for isolated sounds: given a lone letter or phonetic symbol it tends to say the letter name or add a vowel, and vendors' phoneme tags are designed for whole words (ElevenLabs; Microsoft Q&A; OpenAI forum; Mandis, 2025). AI is reliable for whole words, for cleaning up a recording, and for turning one person's recording into a consistent voice (ElevenLabs Voice Isolator and Voice Changer). So the preferred method is: a grown-up records every sound, AI cleans it and optionally changes the voice, and any sound that still isn't pure is cut out of a whole word that TTS said. Compared approaches and the best one for each sound are in the research note.

**Rules for any AI voice or media in the app.**
1. Use a plan that grants commercial use and keep a record of tool, plan, voice and date for every file (`sounds/SOURCES.md` when sounds are swapped). ElevenLabs' free plan does not include a commercial licence; content made on a paid plan can be used indefinitely, except Beta features.
2. Tell grown-ups the voice is AI-generated (OpenAI's usage policies require it; we do it for every tool) and keep every credit line a licence requires.
3. Never clone or imitate a real person's voice without their written consent, never a child's voice, and never send children's recordings or data to an AI service (design rule 8).
4. Replace a whole set of sounds at once in one voice, after listening on the review page. Keep the Phonicademy credit until none of its files remain.
5. AI-drafted words, sentences and stories are drafts: they ship only if `soundgardenCheck()` returns `[]` and Dean has read them (Education Week, 2026, reports chatbots slip untaught phonics patterns into "decodable" text).

**Ranked by teaching value**, other AI uses are: drafting decodable stories (high, with the check above), narration of words and stories in the same voice as the letter sounds (medium-high), illustrations to replace emoji (lower; design rule 6 still applies). AI listening to children read is not recommended.

## Sources

- heise online (2025). *iOS 26 and iPadOS 26: changed web app behaviour on the home screen* (checked 2026-12-18). https://heise.de/-10749652
- Firt, M. *iOS PWA Compatibility* (checked 2026-12-18). https://firt.dev/notes/pwa-ios/
- WebKit. *Updates to Storage Policy* (persistent storage for home-screen web apps; checked 2026-12-18). https://webkit.org/?p=14403
- WebKit Bugzilla 181849. *"Add to homescreen" apps don't share storage with Safari*. https://bugs.webkit.org/show_bug.cgi?id=181849

- National Reading Panel (2000). *Teaching Children to Read*. NICHD. https://www.nichd.nih.gov/publications/pubs/nrp/findings
- Foorman, B. et al. (2016). *Foundational Skills to Support Reading for Understanding in Kindergarten Through 3rd Grade* (WWC practice guide). https://ies.ed.gov/ncee/wwc/PracticeGuide/21
- Rose, J. (2006). *Independent Review of the Teaching of Early Reading*. UK DfES.
- NSW Department of Education. *Decodable texts*. https://education.nsw.gov.au/teaching-and-learning/curriculum/literacy-and-numeracy/teaching-and-learning-resources/literacy/effective-reading-in-the-early-years-of-school/decodable-texts
- Five from Five. *Teaching consonant blends* (cites Moats, L. (2010), *Speech to Print*). https://fivefromfive.com.au/?p=827
- Oxford Owl. *What is Letters and Sounds?* (Phase 2 graphemes ff, ll, ss; Phase 4 adjacent consonants). https://home.oxfordowl.co.uk/reading/what-is-letters-and-sounds/
- DfES (2007). *Letters and Sounds: Principles and Practice of High Quality Phonics*, Phase 4 (adjacent consonants). Summary: https://spellzone.com/curriculum/letters-and-sounds/phase-4.cfm
- DfES (2007). *Letters and Sounds*, Phase 3 (ai ee igh oa oo oo ar or ur ow oi ear air ure er) and Phase 5 (alternative pronunciations such as ow in *snow*). https://assets.publishing.service.gov.uk/media/5a7aa7b6e5274a34770e630c/Letters_and_Sounds_-_DFES-00281-2007.pdf
- UK Department for Education. *Validation of systematic synthetic phonics programmes: core criteria*. https://www.gov.uk/government/publications/phonics-teaching-materials-core-criteria-and-self-assessment/validation-of-systematic-synthetic-phonics-programmes-supporting-documentation
- Education Endowment Foundation. *Teaching and Learning Toolkit: Phonics*. https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/phonics
- Gough, P. & Tunmer, W. (1986). Decoding, reading, and reading disability. *Remedial and Special Education*, 7(1).
- Scarborough, H. (2001). Connecting early language and literacy to later reading (dis)abilities. In *Handbook of Early Literacy Research*.
- Ehri, L. (2005). Learning to read words: theory, findings, and issues. *Scientific Studies of Reading*, 9(2). Ehri, L. (2014). Orthographic mapping in the acquisition of sight word reading. *Scientific Studies of Reading*, 18(1).
- UFLI Foundations (University of Florida Literacy Institute). *Irregular and high-frequency words*. https://ufli.education.ufl.edu/resources/teaching-resources/instructional-activities/irregular-and-high-frequency-words/
- Farrell, L., Hunter, M. & Osenga, T. *A new model for teaching high-frequency words*. Reading Rockets. https://www.readingrockets.org/article/new-model-teaching-high-frequency-words
- Kilpatrick, D. (2015). *Essentials of Assessing, Preventing, and Overcoming Reading Difficulties*. Wiley.
- Dunlosky, J. et al. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*, 14(1).
- Cepeda, N. et al. (2006). Distributed practice in verbal recall tasks. *Psychological Bulletin*, 132(3).
- ElevenLabs. *Pronunciation*, *Voice changer*, *Voice isolator* and *Can I publish the content I generate on the platform?* (checked 2026-12-18). https://elevenlabs.io/docs/product/prompting/pronunciation, https://elevenlabs.io/docs/overview/capabilities/voice-changer, https://elevenlabs.io/docs/overview/capabilities/voice-isolator, https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
- OpenAI. *Text to speech* guide (usage policy on disclosure; model shutdown dates; checked 2026-12-18). https://developers.openai.com/api/docs/guides/text-to-speech
- Microsoft Q&A. *Inconsistencies in IPA pronunciation in text to speech*. https://learn.microsoft.com/en-us/answers/questions/2116545/inconsistencies-in-ipa-pronunciation-in-text-to-sp
- OpenAI developer forum. *Any idea why text-to-speech hallucinate when using phonetic symbols?* https://community.openai.com/t/any-idea-why-text-to-speech-hallucinate-when-using-phonetic-symbols/1276716
- Mandis, G. (2025). *Exploring phonics with OpenAI*. https://george.mand.is/2025/06/exploring-phonics-with-openai/
- Schwartz, S. (2026). *Using AI-generated text in reading class? Watch for these pitfalls*. Education Week. https://www.edweek.org/technology/using-ai-generated-text-in-reading-class-watch-for-these-pitfalls/2026/09
- Weiser, B. & Mathes, P. (2011). Using encoding instruction to improve the reading and spelling performances of elementary students at risk for literacy difficulties: a best-evidence synthesis. *Review of Educational Research*, 81(2). https://www.jstor.org/stable/23014367
- Reading Rockets. *Elkonin boxes*. https://www.readingrockets.org/classroom/classroom-strategies/elkonin-boxes
- UFLI. *Using Elkonin boxes*. https://ufli.education.ufl.edu/wp-content/uploads/2022/01/Using-Elkonin-Boxes-Handout.pdf
- UFLI Foundations Assessment (University of Florida Literacy Institute, 2025). https://ufli.education.ufl.edu/wp-content/uploads/2025/08/UFLIAssessment_081025_v2.pdf
- Tortorelli, L. S., Bowles, R. P., & Skibbe, L. E. (2017). Easy as AcHGzrjq: The Quick Letter Name Knowledge Assessment. *The Reading Teacher*, 71(2), 145–156. https://files.eric.ed.gov/fulltext/ED613936.pdf
- James, K. H. & Engelhardt, L. (2012). The effects of handwriting experience on functional brain development in pre-literate children. *Trends in Neuroscience and Education*, 1(1), 32–42. https://pmc.ncbi.nlm.nih.gov/articles/PMC4274624
- Ibaibarriaga, G., Acha, J. & Perea, M. (2025). The impact of handwriting and typing practice in children's letter and word learning: implications for literacy development. *Journal of Experimental Child Psychology*, 253, 106195. https://www.uv.es/mperea/HandwritingJECP.pdf
- Mayer, C., Wallner, S., Budde-Spengler, N., Braunert, S., Arndt, P. A. & Kiefer, M. (2020). Literacy training of kindergarten children with pencil, keyboard or tablet stylus. *Frontiers in Psychology*, 10, 3054. https://pmc.ncbi.nlm.nih.gov/articles/PMC6987467
- UK Department for Education. *Phonics screening check: structure and content of the check* (checked 2026-12-18). https://www.gov.uk/government/publications/phonics-screening-check-sample-materials-and-training-video/phonics-screening-check-structure-and-content-of-the-check
- Oxford Owl. *Year 1 phonics screening check* (threshold of 32 of 40; checked 2026-12-18). https://home.oxfordowl.co.uk/year-1-phonics-screening-check/
- Shanahan, T. *Which should we use, nonsense word tests or word ID tests?* Shanahan on Literacy (checked 2026-12-18). https://shanahanonliteracy.com/blog/which-should-we-use-nonsense-word-tests-or-word-id-tests
- Wilkins, A., Cleave, R., Grayson, N. & Wilson, L. (2009). Typography for children may be inappropriately designed. *Journal of Research in Reading*, 32(4), 402–412. https://repository.essex.ac.uk/1476/
- Zorzi, M. et al. (2012). Extra-large letter spacing improves reading in dyslexia. *PNAS*, 109(28), 11455–11459. https://pubmed.ncbi.nlm.nih.gov/22665803/
- Wery, J. J. & Diliberto, J. A. (2017). The effect of a specialized dyslexia font, OpenDyslexic, on reading rate and accuracy. *Annals of Dyslexia*, 67(2), 114–127. https://pmc.ncbi.nlm.nih.gov/articles/PMC5629233
- Kuster, S. M. et al. (2018). Dyslexie font does not benefit reading in children with or without dyslexia. *Annals of Dyslexia*, 68(1), 25–42. https://pmc.ncbi.nlm.nih.gov/articles/PMC5934461
- Azzarello, C., Paek, S. H., Hodge, C., Jameson, M. & Lewis, J. (2026). Does font improve reading in dyslexic children? Meta-analysis of dyslexia-friendly fonts and dyslexic children's reading performance. *Annals of Dyslexia*. https://strathprints.strath.ac.uk/97732/
- W3C. *Understanding SC 2.3.3: Animation from Interactions* (checked 2026-12-18). https://w3.org/WAI/WCAG21/Understanding/animation-from-interactions
- Anthony, J. L. & Francis, D. J. (2005). Development of phonological awareness. *Current Directions in Psychological Science*, 14(5), 255–259. https://homepage.villanova.edu/diego.fernandezduque/Teaching/CognitivePsychology/Lectures_and_Labs/s9Language/CurrDirPhonoAwareness.pdf
- Moats, L. & Tolman, C. (2009). *The development of phonological skills*. Excerpted from LETRS, Reading Rockets (checked 2026-12-18). https://www.readingrockets.org/topics/developmental-milestones/articles/development-phonological-skills
- Walker, R. *Feel the beat: playing with syllables*. Reading Rockets (checked 2026-12-18). https://www.readingrockets.org/topics/phonological-and-phonemic-awareness/articles/feel-beat-playing-syllables
- McCandliss, B., Beck, I. L., Sandak, R. & Perfetti, C. (2003). Focusing attention on decoding for children with poor reading skills: design and preliminary tests of the Word Building intervention. *Scientific Studies of Reading*, 7(1), 75–104 (checked 2026-12-18). https://sites.pitt.edu/~perfetti/PDF/Focusing%20attention%20decoding%20children%20with%20poor%20reading-%20MCandlis%20et%20al..pdf
- What Works Clearinghouse (2007, 2010). *Dialogic Reading* intervention reports (oral language: positive effects, preschool; checked 2026-12-18). https://ies.ed.gov/ncee/WWC/Intervention/271
- Whitehurst, G. J. *Dialogic reading: an effective way to read aloud with young children*. Reading Rockets (PEER and CROWD prompts; checked 2026-12-18). https://www.readingrockets.org/topics/early-literacy-development/articles/dialogic-reading-effective-way-read-aloud-young-children
- Shanahan, T. et al. (2010). *Improving Reading Comprehension in Kindergarten Through 3rd Grade* (WWC practice guide, NCEE 2010-4038; checked 2026-12-18). https://www.shanahanonliteracy.com/upload/publications/44/pdf/readingcomp_pg_092810.pdf
- Therrien, W. J. (2004). Fluency and comprehension gains as a result of repeated reading: A meta-analysis. *Remedial and Special Education*, 25(4), 252–261. https://apps.asha.org/EvidenceMaps/Articles/ArticleSummary/903ec865-92fd-4ca5-9cea-8534b161420a
- National Early Literacy Panel (2008). *Developing Early Literacy: Report of the National Early Literacy Panel*. Summary (checked 2026-12-18): https://nichd.nih.gov/publications/pubs/Documents/NELPSummary.pdf
- Piasta, S., Purpura, D. & Wagner, R. (2010). Fostering alphabet knowledge development: a comparison of two instructional approaches. *Reading and Writing*, 23(6), 607–626. https://pmc.ncbi.nlm.nih.gov/articles/PMC2885812
- Piasta, S. & Wagner, R. (2010). Developing early literacy skills: a meta-analysis of alphabet learning and instruction. *Reading Research Quarterly*, 45(1), 8–38. https://pmc.ncbi.nlm.nih.gov/articles/PMC2910925

## Change log

- 2026-12-17: First version.
- 2026-12-17: §2.5 now says what counts as "taught" (sounds and spelling patterns), with the NSW decodable texts guidance and Letters and Sounds Phase 4 as sources.
- 2026-12-18: §2.6 now says how heart words are taught in the app (permanent and temporary heart parts, at most two new per lesson, find-the-word practice), citing UFLI and Farrell, Hunter & Osenga.
- 2026-12-18: §2.5 now says how level 5 handles adjacent consonants (blended sound by sound) and double letters (one sound, one tile), citing Five from Five (Moats 2010) and Oxford Owl on Letters and Sounds. §6 table updated.
- 2026-12-18: New §8 "Sounds, voices and AI tools": what a good built-in sound is, what AI voice tools can and can't do for phonics sounds, rules for AI voices and media, and a ranking of other AI uses. Detail and recipe in research/ai-sounds.md; review page in tools/sound-review.html.
- 2026-12-18: §2.4 now says how the dictation activity works (sound boxes, confusable distractors, missing sound named), citing Weiser & Mathes (2011), Reading Rockets and UFLI on Elkonin boxes.
- 2026-12-18: §4 now covers placement (start at the first set not yet secure, short sampled check, grown-up decides), citing the UFLI Foundations Assessment and Tortorelli, Bowles & Skibbe (2017).
- 2026-12-18: §2.5 now says how level 6 teaches the vowel teams ai ee igh oa and long and short oo, citing Letters and Sounds Phase 3 (DfES 2007; Oxford Owl). §6 table updated.
- 2026-12-18: §2.4 now covers forming letters by hand (tracing as a scaffold, then free writing), citing James & Engelhardt (2012), Ibaibarriaga et al. (2025) and Mayer et al. (2020).
- 2026-12-18: §5 now says how "Read it again" works (tap each word while re-reading, sound out a stuck word, a flower for up to three re-reads a day), citing Therrien (2004).
- 2026-12-18: §4 now says how the grown-ups' progress page shows mastery (known, still tricky, what to practise next). No new sources: it applies §4's "mastery before moving on".
- 2026-12-18: §4 now covers checking real decoding with made-up words and how the "Alien words" check works, citing the DfE phonics screening check, Oxford Owl and Shanahan.
- 2026-12-18: §2.5 now says how level 7 teaches ar or ur ow oi er (ur and er share a sound and a recording; ow as in cow, other pronunciations later), citing Letters and Sounds Phases 3 and 5 (DfES 2007; Oxford Owl). §6 table updated.
- 2026-12-18: §3 now says how the Seedlings rhyme and syllable games work (yes/no rhyme judgement, clap once per beat, answer modelled after a miss, played before the letter-sound games), citing Anthony & Francis (2005), Moats & Tolman (2009) and Walker (Reading Rockets).
- 2026-12-18: §7 now says how design rule 8 is met: offline use and installing to the home screen (always-fresh page, saved sounds, iPad home-screen apps keep separate progress), citing heise (2025), Firt, WebKit's storage policy and WebKit bug 181849.
- 2026-12-18: §7 now covers the "Easier to read" settings (text size, letter spacing, fonts with a one-storey a, less motion), citing Wilkins et al. (2009), Zorzi et al. (2012), Wery & Diliberto (2017), Kuster et al. (2018), Azzarello et al. (2026) and WCAG 2.3.3.
- 2026-12-18: §5 now says how "Story talk" works (one why and one what-next or what-about-you question after each story, read aloud, no wrong answer, nothing saved), citing the WWC dialogic reading reports, Whitehurst (Reading Rockets) and Shanahan et al. (2010).
- 2026-12-18: §3 now covers letter names for Seedlings (name and sound shown apart, sounds first, Sprouts stay sound-first), citing the National Early Literacy Panel (2008), Piasta, Purpura & Wagner (2010) and Piasta & Wagner (2010).
- 2026-12-18: §3 now covers changing sounds with letters and how "Change a sound" (word chains) works (one sound per link, position named after a miss, a short chain in each lesson), citing McCandliss, Beck, Sandak & Perfetti (2003).
