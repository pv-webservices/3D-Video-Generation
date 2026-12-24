"""Record the missing lines of a part with the project's local Hindi voices.
py -3.14 Dadi/Series/speak.py 1

Narration uses the approved male voice. Dadi, and Kesar when she borrows Dadi's voice, use the older female voice
of the Chhutki cast. Takes are cached by their text.
"""
import gc
import importlib.util
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from tokenizers import Tokenizer

sys.stdout.reconfigure(encoding='utf8')
HOME = Path(__file__).resolve().parents[1]
RATE = 24000
MAX_TOKENS = 235
START, STOP, SILENT = 6561, 6562, 18
STYLE = np.array([.52], np.float32)

spec = importlib.util.spec_from_file_location('pilot', HOME.parent / 'Stoneman/greybox/pilot/hindi-line.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


WOMEN = {'dadi': (.08, .9), 'kesar': (.08, .8), 'maa': (.55, .86), 'dulhan': (.7, .8)}  # Alpha weight and speed. Kesar is the same voice, slower; as his mother, younger; as herself (dulhan), younger still.


def take_name(text, role='narr'):
    return role + '-' + sha256(text.encode()).hexdigest()[:10] + '.wav'


def wanted(part, roles=('narr', 'recap', 'outro')):
    for raw in (HOME / f'Part{part}/script.tsv').read_text(encoding='utf8').splitlines():
        if raw and raw[0] not in '#@' and raw.split('\t')[0] in roles:
            yield raw.split('\t')[1].replace(' / ', ' ')


def speech_tokens(text, tokenizer, embed, model, voice):
    ids = np.array([tokenizer.encode('[hi]' + text.replace('।', '.')).ids], np.int64)
    if tokenizer.token_to_id('[UNK]') in ids:
        raise ValueError('The voice cannot read: ' + text)
    position = np.where(ids >= START, 0, np.arange(ids.shape[1])[None] - 1).astype(np.int64)
    past = {p.name: np.empty((1, 16, 0, 64), np.float32) for p in model.get_inputs() if p.name.startswith('past_key_values.')}
    length, tokens = 0, []
    for i in range(MAX_TOKENS):
        x = embed.run(None, dict(input_ids=ids, position_ids=position, exaggeration=STYLE))[0]
        x = x if i else np.concatenate([voice, x], axis=1)
        length += x.shape[1]
        scores, *state = model.run(None, dict(past, inputs_embeds=x, attention_mask=np.ones((1, length), np.int64)))
        past = dict(zip(past, state))
        logits = scores[0, -1, :]
        used = list({START, *tokens})
        logits[used] = np.where(logits[used] > 0, logits[used] / 1.2, logits[used] * 1.2)
        best = int(np.argmax(logits))
        if best == STOP:
            return tokens
        tokens.append(best)
        if len(tokens) > SILENT and len(set(tokens[-SILENT:])) == 1:
            raise ValueError('The voice got stuck on: ' + text)
        ids, position = np.array([[best]], np.int64), np.array([[i + 1]], np.int64)
    raise ValueError('The line is too long for one take: ' + text)


# Lines that came out unclear as written, with the reading that was understood.
SPOKEN = {
    'फिर दो जोड़ी क़दम सीढ़ियाँ उतरे।': 'फिर, दो जोड़ी कदम सीढ़ियाँ उतरे।',
    'लालटेन जलाकर मेरे सिरहाने बैठी रहीं।': 'लालटेन जलाकर, मेरे सिरहाने बैठी रहीं।',
    'फिर किसी ने दादी को चप्पल पहनाई।': 'फिर किसी ने, दादी को चप्पल पहनाई।',
    'फिर भी हर सुबह चप्पल सीधी रखी होती है।': 'फिर भी हर सुबह, चप्पल सीधी रखी होती है।',
    'अंदर एक लाल चुनरी थी।': 'अंदर, एक लाल चुनरी थी।',
    'मैंने आँख नहीं खोली।': 'मैंने आँख, नहीं खोली!',
}


def readings(text):
    """The same words with other punctuation. A line that loops or is clipped usually works in one of these."""
    bare = text.replace('।', '').replace(',', '').replace('?', '')
    return [text, bare + '।', text.replace('।', '!'), bare + '...', bare + '?', bare + '!']


def best_tokens(text, *engines):
    for reading in readings(SPOKEN.get(text, text)):
        try:
            tokens = speech_tokens(reading, *engines)
        except ValueError:
            continue
        if len(tokens) > len(text) * 1.1:
            return tokens
    raise ValueError('No reading of this line worked: ' + text)


def record_women(parts):
    jobs = [(HOME / f'Part{p}/work/takes' / take_name(text, role), role, text) for p in parts for role in WOMEN for text in wanted(p, (role,))]
    jobs = [job for job in jobs if not job[0].exists()]
    if not jobs:
        return
    sys.path.insert(0, str(HOME.parent / 'Chhutki'))
    from voices import save, take
    for f, role, text in jobs:
        f.parent.mkdir(parents=True, exist_ok=True)
        x = take(text, *WOMEN[role])
        save(f, x)
        print(f.name, round(len(x) / RATE, 2), text, flush=True)


def main(parts):
    record_women(parts)
    jobs = [(HOME / f'Part{p}/work/takes' / take_name(text), text) for p in parts for text in wanted(p)]
    jobs = [(f, text) for f, text in jobs if not f.exists()]
    if not jobs:
        return
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(pilot.voice), '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'])
    encoder = pilot.engine('speech_encoder')
    voice, prompt, speaker, features = encoder.run(None, {'audio_values': np.frombuffer(raw, np.float32)[None, :]})
    del encoder
    gc.collect()
    tokenizer = Tokenizer.from_file(str(pilot.root / 'tokenizer.json'))
    embed, model = pilot.engine('embed_tokens'), pilot.engine('language_model_q4')
    spoken = [(f, text, best_tokens(text, tokenizer, embed, model, voice)) for f, text in jobs]
    del embed, model
    gc.collect()
    decoder = pilot.engine('conditional_decoder')
    for f, text, tokens in spoken:
        y = decoder.run(None, dict(speaker_embeddings=speaker, speaker_features=features,
                                   speech_tokens=np.concatenate([prompt, np.array([tokens], np.int64)], axis=1)))[0].ravel()
        if not np.isfinite(y).all() or abs(y).max() < 1e-4:
            raise ValueError('Empty take: ' + text)
        f.parent.mkdir(parents=True, exist_ok=True)
        wavfile.write(f, RATE, np.int16(y * (.89 / abs(y).max()) * 32767))
        print(f.name, round(len(y) / RATE, 2), text, flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
