"""
Chatterbox TTS Bahasa Indonesia — Replicate Predictor (Cog)

Input : text (teks yang mau diucapkan)
Output: file wav (16kHz)
"""
import os
import tempfile
from pathlib import Path

import torch
from cog import BasePredictor, Input, Path as CogPath
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
from chatterbox.tts import ChatterboxTTS

# Repo + checkpoint model Bahasa Indonesia
MODEL_REPO = "grandhigh/Chatterbox-TTS-Indonesian"
CHECKPOINT_FILENAME = "t3_cfg.safetensors"


class Predictor(BasePredictor):
    def setup(self) -> None:
        """Load model sekali; dipanggil saat container start (bukan per-request)."""
        device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = ChatterboxTTS.from_pretrained(device=device)

        # Unduh checkpoint Indonesia & timpa T3
        checkpoint_path = hf_hub_download(repo_id=MODEL_REPO, filename=CHECKPOINT_FILENAME)
        t3_state = load_file(checkpoint_path, device="cpu")
        self.model.t3.load_state_dict(t3_state)
        self.model.t3.eval()

        torch.cuda.empty_cache()

    def predict(
        self,
        text: str = Input(description="Teks yang akan diucapkan", default="Saya akan lawan, saya akan lawan!"),
    ) -> CogPath:
        wav = self.model.generate(text)

        out_path = Path(tempfile.mkdtemp()) / "output.wav"
        import torchaudio

        torchaudio.save(str(out_path), wav, self.model.sr)
        return CogPath(str(out_path))
