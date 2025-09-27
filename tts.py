from gtts import gTTS

# Read the text file
with open("speech.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Convert text to speech
tts = gTTS(text, lang="en")

# Save as an audio file
tts.save("speech.mp3")

print("Audio file saved as speech.mp3")