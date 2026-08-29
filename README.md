# Replicate (Cog) — Chatterbox TTS Bahasa Indonesia

Deploy TTS bahasa Indonesia ke Replicate.

## Struktur

```
replicate/
├── cog.yaml      # definisi image (Python 3.12 + CUDA 12.4 + chatterbox-tts)
└── predict.py    # Predictor: setup() load model, predict() generate wav
```

## Deploy

1. Push folder ini ke GitHub (repo publik).
2. Di [replicate.com/create](https://replicate.com/create), pilih repo GitHub tsb → Replicate build image otomatis.
3. Pilih hardware **gpu-a40-large** (48GB VRAM).
4. Setelah build, model bisa dipanggil via API / web UI.

## API (contoh dengan curl)

```bash
curl -X POST \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input": {"text": "Saya akan lawan, saya akan lawan!"}}' \
  https://api.replicate.com/v1/models/{owner}/{name}/predictions
```

### Input

| Parameter | Tipe | Default | Keterangan |
|---|---|---|---|
| `text` | string | "Saya akan lawan..." | Teks yang diucapkan |

### Output

`output.wav` (16kHz) — URL file tersedia di response prediction.

## Catatan

- **Panggilan pertama lambat** (±1-2 menit): Replicate download model ±5GB dari Hugging Face & simpan di disk instance. Panggilan berikutnya cepat (<10 detik) selama instance masih panas.
- **Biaya**: billing per detik penggunaan GPU. Generate sekali biasanya 5-15 detik. Instance tidur otomatis setelah idle (default 5 menit, bisa diatur).
- **Publish**: "visibility public" agar bisa dipakai orang lain.
