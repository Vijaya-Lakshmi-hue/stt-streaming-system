from faster_whisper import WhisperModel
import os

os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

model = None


def load_model():

    global model

    if model is None:

        print("[MODEL] Loading optimized Whisper BASE model...")

        model = WhisperModel(
            "base",
            compute_type="int8",
            download_root="./models"
        )

    return model


def transcribe_audio(file_path: str):

    model = load_model()

    segments, info = model.transcribe(
        file_path,
        beam_size=5,
        vad_filter=True
    )

    text = ""

    for segment in segments:

        text += segment.text + " "

    return text.strip()