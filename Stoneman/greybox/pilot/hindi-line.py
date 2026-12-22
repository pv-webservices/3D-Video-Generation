"""Render only the Hindi opening with the approved local voice, using CPU inference.
Model and input conventions https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX
"""
import gc
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

folder = Path(__file__).resolve().parent
voice = folder.parents[2] / "voice" / "hm_psi.mp3"
model = Path.home() / ".cache/huggingface/hub/models--onnx-community--chatterbox-multilingual-ONNX"
root = model / "snapshots" / (model / "refs/main").read_text().strip()
line = "उन्नीस सौ उनसठ में, बिहार की एक पहाड़ी पार करते हुए फाल्गुनी देवी फिसल गईं।"


def engine(name):
    config = ort.SessionOptions()
    config.intra_op_num_threads = 3
    config.inter_op_num_threads = 1
    config.enable_cpu_mem_arena = False
    config.enable_mem_pattern = False
    if name == "conditional_decoder":
        config.intra_op_num_threads=2
        config.inter_op_num_threads=2
        config.enable_mem_reuse=False
        config.add_session_config_entry("session.disable_prepacking","1")
        config.execution_mode=ort.ExecutionMode.ORT_PARALLEL
    else:
        config.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
    print('Load',name,flush=True)
    return ort.InferenceSession(str(root / "onnx" / (name + ".onnx")), config, providers=["CPUExecutionProvider"])


def speak(text):
    audio = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(voice), "-ac", "1", "-ar", "24000", "-f", "f32le", "-"])
    samples = np.frombuffer(audio, np.float32)[None, :]
    encoder = engine("speech_encoder")
    conditioning, prompt, speaker, features = encoder.run(None, {"audio_values": samples})
    del encoder
    gc.collect()
    tokenizer = Tokenizer.from_file(str(root / "tokenizer.json"))
    ids = np.array([tokenizer.encode("[hi]" + text).ids], np.int64)
    print("Hindi input tokens", ids.shape[1], "unknown", (ids == tokenizer.token_to_id("[UNK]")).sum(), flush=True)
    emb = engine("embed_tokens")
    lm = engine("language_model_q4")
    opts = {"input_ids": ids, "position_ids": np.where(ids >= 6561, 0, np.arange(ids.shape[1])[None] - 1).astype(np.int64),
            "exaggeration": np.array([float(os.environ.get("HI_STYLE", "0.52"))], np.float32)}
    history = {p.name: np.empty((1,16,0,64), np.float32) for p in lm.get_inputs() if p.name.startswith("past_key_values.")}
    mask = 0
    tokens = []
    for i in range(215):
        inp = emb.run(None, opts)[0]
        if i == 0:
            inp = np.concatenate([conditioning, inp], axis=1)
        mask += inp.shape[1]
        scores, *past = lm.run(None, dict(history, inputs_embeds=inp, attention_mask=np.ones((1,mask), np.int64)))
        history = dict(zip(history, past))
        logits = scores[0,-1,:]
        used = list(set([6561]+tokens))
        logits[used] = np.where(logits[used] > 0, logits[used] / 1.2, logits[used] * 1.2)
        next_id = int(np.argmax(logits))
        if next_id == 6562:
            break
        tokens.append(next_id)
        opts.update(input_ids=np.array([[next_id]], np.int64), position_ids=np.array([[i+1]], np.int64))
    print("Speech tokens", len(tokens), flush=True)
    del emb, lm, history, past
    gc.collect()
    decoder = engine("conditional_decoder")
    print('Decoding wave', flush=True)
    y = decoder.run(None, {"speaker_embeddings": speaker, "speaker_features": features,
                           "speech_tokens": np.concatenate([prompt, np.array([tokens], np.int64)], axis=1)})[0].ravel()
    if not np.isfinite(y).all() or np.max(abs(y)) < 0.0001:
        raise ValueError("Empty synthesis")
    return np.asarray(y * (.89 / np.max(abs(y))), dtype="<f4").tobytes()


if __name__ == "__main__":
    speech = speak(os.environ.get("HI_LINE", line).replace("।", "."))
    print("Audio seconds", len(speech)/96000, flush=True)
    movie = folder / "review" / "opening-clean.mp4"
    # Keep test speech inside a review video until the audio export is requested.
    cmd = ["ffmpeg","-v","error","-y","-i",str(movie),"-f","f32le","-ar","24000","-ac","1","-i","-",
           "-map","0:v","-map","1:a","-vf","tpad=stop_mode=clone:stop_duration=8","-c:v","libx264","-preset","veryfast",
           "-threads","2","-crf","15","-c:a","aac","-b:a","160k","-shortest", str(folder/"review"/os.environ.get("HI_REVIEW", "hindi-timing.mp4"))]
    subprocess.run(cmd, input=speech,check=True)
