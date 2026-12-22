"""Transcribe every take with a local Whisper model and score it against the script. Flags takes that need a listen."""
import difflib, re, sys, unicodedata
from pathlib import Path
import numpy as np, torch
from scipy import signal
from scipy.io import wavfile
from transformers import WhisperConfig, WhisperForConditionalGeneration, WhisperFeatureExtractor, WhisperTokenizer
sys.stdout.reconfigure(encoding='utf8')
torch.set_num_threads(4)
HERE = Path(__file__).parent
WEIGHTS = Path.home()/'.cache/whisper/base.pt'
TINY = next((Path.home()/'.cache/huggingface/hub/models--openai--whisper-tiny/snapshots').iterdir())
RENAME = [('blocks', 'layers'), ('mlp.0', 'fc1'), ('mlp.2', 'fc2'), ('mlp_ln', 'final_layer_norm'), ('cross_attn_ln', 'encoder_attn_layer_norm'), ('cross_attn', 'encoder_attn'),
          ('attn_ln', 'self_attn_layer_norm'), ('.attn.', '.self_attn.'), ('.query', '.q_proj'), ('.key', '.k_proj'), ('.value', '.v_proj'), ('.out.', '.out_proj.'),
          ('decoder.ln.', 'decoder.layer_norm.'), ('ln_post', 'layer_norm'), ('token_embedding', 'embed_tokens'), ('encoder.positional_embedding', 'encoder.embed_positions.weight'), ('decoder.positional_embedding', 'decoder.embed_positions.weight')]

def model():
    data = torch.load(WEIGHTS, map_location='cpu', weights_only=True)
    d = data['dims']
    cfg = WhisperConfig(vocab_size=d['n_vocab'], num_mel_bins=d['n_mels'], d_model=d['n_audio_state'], encoder_layers=d['n_audio_layer'], decoder_layers=d['n_text_layer'],
                        encoder_attention_heads=d['n_audio_head'], decoder_attention_heads=d['n_text_head'], encoder_ffn_dim=4*d['n_audio_state'], decoder_ffn_dim=4*d['n_text_state'])
    state = {}
    for k, v in data['model_state_dict'].items():
        for a, b in RENAME: k = k.replace(a, b)
        state['model.'+k] = v.float()
    state['proj_out.weight'] = state['model.decoder.embed_tokens.weight']
    m = WhisperForConditionalGeneration(cfg)
    missing, extra = m.load_state_dict(state, strict=False)
    assert not extra and not [x for x in missing if 'embed_positions' not in x], (missing, extra)
    return m.eval()

SOUNDS = {c: v for v, chars in dict(k='कखکقkq', g='गघگغg', c='चछچc', j='जझجزذضظjz', t='टठतथتٹطt', d='डढदधدڈd', n='नणنn', p='पफپفpf', b='बभبb', m='मمm', r='रرڑr', l='लلl', s='सशषسشصثs').items() for c in chars}

def skeleton(s):
    """Consonant sounds only, so Devanagari, Urdu and Latin spellings of one sentence compare equal."""
    s = unicodedata.normalize('NFC', s.lower()).replace('ड़', 'र').replace('ढ़', 'र').replace('ड\u093c', 'र').replace('ढ\u093c', 'र')
    s = s.replace('&', 'और').replace('2', 'दो').replace('5', 'पांच').replace('30', 'तीस').replace('1', 'एक')
    return re.sub(r'(.)\1+', r'\1', ''.join(SOUNDS.get(ch, '') for ch in s))

if __name__ == '__main__':
    # Usage: hear.py [folder] [cue numbers]
    only = {int(a) for a in sys.argv[1:] if a.isdigit()}
    folder = next((Path(a) for a in sys.argv[1:] if not a.isdigit()), HERE)
    lines = (folder/'lines.txt').read_text(encoding='utf8').splitlines()
    fx, tk, m = WhisperFeatureExtractor(), WhisperTokenizer.from_pretrained(TINY), model()
    sot, eot = tk.convert_tokens_to_ids('<|startoftranscript|>'), tk.convert_tokens_to_ids('<|endoftext|>')
    head = [sot]+tk.convert_tokens_to_ids(['<|hi|>', '<|transcribe|>', '<|notimestamps|>'])
    found = [(n, next((folder/'work').glob(f'{n:02}-*.wav'), None)) for n in range(1, len(lines)+1)]
    found = [(n, f) for n, f in found if f and (not only or n in only)]
    clips = [signal.resample_poly(wavfile.read(f)[1].astype('f')/32768, 2, 3) for _, f in found]
    scores = []
    for i in range(0, len(found), 8):
        feats = fx(clips[i:i+8], sampling_rate=16000, return_tensors='pt').input_features
        with torch.inference_mode():
            enc = m.model.encoder(feats)
            ids = torch.tensor([head]*len(feats)); done = torch.zeros(len(feats), dtype=torch.bool)
            past, step = None, ids
            for _ in range(110):
                out = m(encoder_outputs=enc, decoder_input_ids=step, past_key_values=past, use_cache=True)
                past, logits = out.past_key_values, out.logits[:, -1]
                nxt = logits.argmax(-1); nxt[done] = eot
                step = nxt[:, None]; ids = torch.cat([ids, step], 1); done |= nxt == eot
                if done.all(): break
        for (n, f), row in zip(found[i:i+8], ids):
            text = tk.decode(row[len(head):], skip_special_tokens=True)
            score = difflib.SequenceMatcher(None, skeleton(lines[n-1]), skeleton(text), autojunk=False).ratio()
            scores.append(score)
            print(f'{n:2} {score:.2f}', '<<' if score < .6 else '  ', lines[n-1], '|', text.strip(), flush=True)
    print('mean', round(float(np.mean(scores)), 3))
