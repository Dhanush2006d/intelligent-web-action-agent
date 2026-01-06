import speech_recognition as sr
import pyaudio

# List microphones
pa = pyaudio.PyAudio()
print("Available microphones:")
for i in range(pa.get_device_count()):
    info = pa.get_device_info_by_index(i)
    if info.get("maxInputChannels") > 0:
        print(i, info["name"])

# CHANGE THIS NUMBER to a valid mic index from above
MIC_INDEX = int(input("Enter microphone index: "))

r = sr.Recognizer()

with sr.Microphone(device_index=MIC_INDEX) as source:
    print("🎙️ Calibrating microphone...")
    r.adjust_for_ambient_noise(source, duration=1)

    print("🎙️ Speak now...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)
    print("You said:", text)
except Exception as e:
    print("Recognition error:", e)
