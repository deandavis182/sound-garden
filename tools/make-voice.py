#!/usr/bin/env python3
"""Make the ready-made voice clips in voice/ (see voice/SOURCES.md).

Sound Garden says its prompts, words, sentences and stories with clips made here ahead of time, so the app sounds
like a person on every tablet instead of the tablet's robot voice. The voice is Kokoro (an open AI voice, Apache 2.0)
run on this computer; nothing is sent anywhere.

Run it after changing anything the app says (word lists, sentences, stories, prompts):

    node tools/voice-lines.cjs > /tmp/voice-lines.json
    python3 tools/make-voice.py /tmp/voice-lines.json            # makes missing clips, removes unused ones
    python3 tools/make-voice.py /tmp/voice-lines.json --check    # only the pronunciation check

Setup (once; Python 3.10 to 3.12, because spaCy doesn't build on newer versions yet):

    pip install kokoro-onnx==0.6.1 misaki==0.9.4 num2words spacy==3.8.* soundfile \
      https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
    mkdir -p ~/.cache/kokoro && cd ~/.cache/kokoro
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

ffmpeg must be installed. Clips are named by a hash of their text, the same hash the page uses (vHash in index.html),
so a line whose text changes gets a new clip and the old one is removed.

Pronunciation: words go through misaki (Kokoro's own text-to-phoneme tool, which reads "read" in "You read it" as
"red"). Every word a child reads has its sounds listed in the page (its sound units), so each word's phonemes are
checked against its sounds; a word that misaki says differently, or doesn't know (made-up syllables such as "lin"
in "lin|ger"), is said from its sounds instead. FIX below holds hand fixes, as phonemes.
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'voice'
MODEL = Path(os.environ.get('KOKORO_DIR', Path.home() / '.cache' / 'kokoro'))
VOICE = 'af_heart'   # Kokoro's best-rated American English voice (grade A in its voice list)
SPEED = 0.9          # a little slower than normal speech, for young listeners
BITRATE = '40k'      # mono mp3, 24 kHz

# Hand fixes: a word (lower case) -> the phonemes to say it with, in misaki's US symbols.
FIX = {
    # beats said one at a time in "Clap the beats" (written for the tablet voice: ap|pull, peet|sa)
    'ap': 'ˈæp', 'mun': 'mˈʌn', 'peet': 'pˈit', 'sa': 'sˈʌ', 'tul': 'tˈʌl', 'kang': 'kˈæŋ', 'guh': 'ɡˈʌ', 'ock': 'ˈɑk',
    # names in The jet in the box and The red wig
    'kim': 'kˈɪm', 'viv': 'vˈɪv',
    # names and sounds in the listen-and-learn stories
    'omar': 'ˈOmɑɹ', "omar's": 'ˈOmɑɹz', 'bea': 'bˈi', 'hoo': 'hˈu',
}
# A letter said on its own is its name ("A" alone is otherwise read as the word a)
LETTER = {'A': 'ˈA'}

# ---------- the page's hash (cyrb53, vHash in index.html) ----------
def vhash(s):
    M = 0xFFFFFFFF
    imul = lambda a, b: (a * b) & M
    h1, h2 = 0xdeadbeef, 0x41c6ce57
    units = s.encode('utf-16-le')
    for i in range(0, len(units), 2):
        c = units[i] | (units[i + 1] << 8)
        h1 = imul(h1 ^ c, 2654435761)
        h2 = imul(h2 ^ c, 1597334677)
    h1 = imul(h1 ^ (h1 >> 16), 2246822507) ^ imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = imul(h2 ^ (h2 >> 16), 2246822507) ^ imul(h1 ^ (h1 >> 13), 3266489909)
    n = 4294967296 * (2097151 & h2) + (h1 & M)
    d = '0123456789abcdefghijklmnopqrstuvwxyz'
    out = ''
    while True:
        n, r = divmod(n, 36)
        out = d[r] + out
        if not n:
            return out

def vkey(t):
    t = t.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    t = re.sub(r'\s+', ' ', t).strip()
    return re.sub(r'[.!]+$', '', t).strip()

# ---------- what each sound unit sounds like, in misaki's US phonemes ----------
# Each entry is a list of accepted spellings. A = ay, I = eye, O = oh, W = ow, Y = oy, ʧ = ch, ʤ = j.
U = {
    'a': ['æ'], 'e': ['ɛ'], 'i': ['ɪ'], 'o': ['ɑ', 'ɔ'], 'u': ['ʌ'],
    's': ['s'], 't': ['t', 'ɾ'], 'p': ['p'], 'n': ['n'], 'm': ['m'], 'd': ['d', 'ɾ'], 'g': ['ɡ'], 'c': ['k'], 'k': ['k'],
    'ck': ['k'], 'q': ['k'], 'r': ['ɹ'], 'h': ['h'], 'b': ['b'], 'f': ['f'], 'ff': ['f'], 'l': ['l'], 'll': ['l'],
    'j': ['ʤ'], 'v': ['v'], 'w': ['w'], 'x': ['ks'], 'y': ['j'], 'z': ['z'], 'zz': ['z'], 'ss': ['s'], 'qu': ['kw'],
    'sh': ['ʃ'], 'ch': ['ʧ'], 'th': ['θ', 'ð'], 'ng': ['ŋ'], 'er': ['ɜɹ', 'əɹ'], 'ur': ['ɜɹ'], 'ar': ['ɑɹ'],
    'or': ['ɔɹ'], 'ee': ['i'], 'ea': ['i'], 'ea-e': ['ɛ'], 'oo': ['u'], 'oo-short': ['ʊ'], 'ai': ['A'], 'ay': ['A'],
    'a-e': ['A'], 'igh': ['I'], 'ie': ['I'], 'i-e': ['I'], 'oa': ['O'], 'o-e': ['O'], 'ow': ['W'], 'ow-oh': ['O'],
    'oi': ['Y'], 'u-e': ['ju'], 'u-e-oo': ['u'], 'ue': ['u', 'ju'], 'ew': ['u'], 'ew-yoo': ['ju'],
    's-says-z': ['z'], 's-z': ['z'], 'ed-t': ['t'], 'ed-d': ['d'], 'ed-id': ['ᵻd', 'ɪd', 'əd'],
    'c-soft': ['s'], 'g-soft': ['ʤ'],
}
SHORT = {'a', 'e', 'i', 'o', 'u'}
VOWEL_UNITS = {u for u, p in U.items() if p[0][0] in 'æɛɪɑɔʌʊiuAIOWYəᵻɜ'}
VOWELS = set('æɛɪɑɔʌʊiuAIOWYəᵻɜa')

def bare(ph):
    return re.sub(r'[ˈˌː]', '', ph)

def expected(units, multi):
    """A regex for the phonemes a word with these sound units should have. In a word of two or more syllables an
    unstressed short vowel may be the weak ə or ᵻ (rabbit = ɹæbᵻt). A doubled consonant across a syllable break is
    said once (rab|bit), t before ch is part of the ch (stretch), n before k or g may be ng (chipmunk), and misaki's
    small ᵊ (seal = siᵊl) is allowed anywhere."""
    parts = []
    for i, u in enumerate(units):
        if u not in U:
            return None
        nxt = units[i + 1] if i + 1 < len(units) else ''
        if nxt and U.get(nxt) == U[u] and u not in SHORT and u not in VOWEL_UNITS:
            continue
        if u == 't' and nxt == 'ch':
            continue
        alts = list(U[u])
        if u == 'n' and nxt in ('k', 'c', 'ck', 'g', 'x'):
            alts.append('ŋ')
        if multi and u in SHORT:
            alts += ['ə', 'ᵻ', 'ᵊ']
        if u == 'er' and multi:
            alts += ['əɹ', 'ɚ']
        parts.append('ᵊ?(?:' + '|'.join(re.escape(a) for a in alts) + ')')
    return re.compile('^' + ''.join(parts) + 'ᵊ?$')

def from_units(units):
    """Phonemes for a word built from its sound units, stressed on its first vowel."""
    out, stressed = '', False
    for u in units:
        p = U[u][0]
        if not stressed and p[0] in VOWELS:
            out += 'ˈ'
            stressed = True
        out += p
    return out

# ---------- text to phonemes ----------
_g2p = None
UNKNOWN = set()
def g2p():
    global _g2p
    if _g2p is None:
        from misaki import en
        _g2p = en.G2P(trf=False, british=False, fallback=None)
    return _g2p

def word_phonemes(w, units):
    """(phonemes, note): misaki's reading if it matches the word's sounds, otherwise built from the sounds."""
    if w in FIX:
        return FIX[w], 'fix'
    ps, _ = g2p()(w)
    ps = ps.strip()
    if units is None:
        return ps, ''
    multi = sum(1 for u in units if U.get(u, ['x'])[0][0] in VOWELS) > 1
    rx = expected(units, multi)
    if rx is None or ('❓' not in ps and rx.match(bare(ps))):
        return ps, ''
    return from_units(units), f'misaki said "{ps}"'

def line_phonemes(text, words):
    """Phonemes for a whole line. Words the child reads are checked against their sounds, as above."""
    t = text.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    if t.strip() in LETTER:
        return LETTER[t.strip()]
    if len(t.split()) == 1 and re.sub(r'[^a-z]', '', t.lower()) in words:
        w = re.sub(r'[^a-z]', '', t.lower())
        return word_phonemes(w, words[w])[0]
    ps, toks = g2p()(t)
    out = []
    for tk in toks:
        w = tk.text.lower()
        p = tk.phonemes or ''
        if w in FIX:
            p = FIX[w]
        elif w in words and (not p or '❓' in p):
            p = word_phonemes(w, words[w])[0]
        elif (not p or '❓' in p) and re.search(r'[a-z]', w):
            UNKNOWN.add(w)
            p = ''
        out.append(p + (tk.whitespace or ''))
    return ''.join(out).strip()

# ---------- audio ----------
def trim(a, sr):
    import numpy as np
    loud = np.where(np.abs(a) > 0.02 * max(1e-6, float(np.abs(a).max())))[0]
    if not len(loud):
        return a
    s = max(0, loud[0] - int(sr * 0.03))
    e = min(len(a), loud[-1] + int(sr * 0.08))
    return a[s:e]

def encode(a, sr, dest):
    import numpy as np, soundfile as sf
    pk = float(np.abs(a).max()) or 1.0
    a = a * (0.8 / pk)
    with tempfile.NamedTemporaryFile(suffix='.wav') as f:
        sf.write(f.name, a, sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f.name, '-ac', '1', '-ar', '24000', '-b:a', BITRATE,
                        '-map_metadata', '-1', str(dest)], check=True)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check_only = '--check' in sys.argv
    data = json.load(open(args[0], encoding='utf8'))
    lines, words = data['lines'], data['words']

    # pronunciation check: every word a child reads, against its sounds
    changed = []
    for w in sorted(words):
        p, note = word_phonemes(w, words[w])
        if note and note != 'fix':
            changed.append(f'  {w} ({" ".join(words[w])}): {note}, said as "{p}"')
    print(f'{len(words)} words checked; {len(changed)} said from their sounds instead of misaki:')
    print('\n'.join(changed))
    if check_only:
        return

    OUT.mkdir(exist_ok=True)
    want = {}
    for t in lines:
        k = vkey(t)
        if k:
            want.setdefault(vhash(k), t)
    have = {p.stem for p in OUT.glob('*.mp3')}
    todo = [(h, t) for h, t in want.items() if h not in have]
    print(f'{len(want)} lines, {len(todo)} clips to make')
    if todo:
        from kokoro_onnx import Kokoro
        k = Kokoro(str(MODEL / 'kokoro-v1.0.onnx'), str(MODEL / 'voices-v1.0.bin'))
        for i, (h, t) in enumerate(todo):
            ph = line_phonemes(t, words)
            if UNKNOWN:  # before the clip is written, or the next run would keep it with the word missing
                sys.exit(f'No phonemes for {sorted(UNKNOWN)} in {t!r}: add them to FIX')
            a, sr = k.create(ph, voice=VOICE, speed=SPEED, is_phonemes=True)
            encode(trim(a, sr), sr, OUT / f'{h}.mp3')
            if i % 100 == 0:
                print(f'  {i}/{len(todo)} {t!r} -> {ph}')
    for h in have - set(want):
        (OUT / f'{h}.mp3').unlink()
    json.dump({'voice': f'kokoro-v1.0 {VOICE}', 'speed': SPEED, 'clips': sorted(want)},
              open(OUT / 'index.json', 'w'), separators=(',', ':'))
    print(f'voice/: {len(want)} clips, {sum(p.stat().st_size for p in OUT.glob("*.mp3")) // 1024} KB')

if __name__ == '__main__':
    main()
