from TTS.api import TTS
import torch

# Load model globally to save RAM
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Loading AI Model on {device}...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

def clone_voice(text, speaker_wav, output_path):
    tts.tts_to_file(
        text=text,
        speaker_wav=speaker_wav,
        language="en",
        file_path=output_path
    )
    return output_path