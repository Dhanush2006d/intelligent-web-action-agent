import whisper
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

MODEL = whisper.load_model("base")

def listen_command():
    duration = 5  # seconds
    fs = 16000

    print("🎙️ Speak your command...")

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    wav.write("command.wav", fs, recording)

    print("🧠 Processing speech...")
    result = MODEL.transcribe("command.wav")

    command = result["text"].lower().strip()
    print("You said:", command)

    return command
