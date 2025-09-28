import argparse
import random
from pathlib import Path
from string import Template

from dotenv import load_dotenv
from openai import OpenAI
from pydub import AudioSegment

VERBS_INPUT_FILE = 'verbs.txt'
PHRASES_OUTPUT_FILE = 'phrases.txt'
SPEECH_OUTPUT_DIR = 'speech'
SPEECH_OUTPUT_FILE = 'speech.mp3'
SILENCE_DURATION_BETWEEN_PHRASES_MS = 1000

PROMPT = Template(f"""
The user wants to learn $target_language. To help them, please
generate a short story (1-4 sentences) that uses the verb $verb.
Give priority to non-complex sentences (up to B2 level) that
would commonly appear in everyday conversations / normal speech.

Please do not provide any other text than the story (in particular,
do not generate translation or explanation).
""")

VOICE_PROMPT = """"
Voice Affect: Calm, composed, and reassuring; project quiet authority and confidence.

Tone: Sincere, empathetic, and gently authoritative—express genuine apology while conveying competence.

Pacing: Steady and moderate; unhurried enough to communicate care, yet efficient enough to demonstrate professionalism.

Emotion: Genuine empathy and understanding; speak with warmth, especially during apologies ("I'm very sorry for any disruption...").

Pronunciation: Clear and precise, emphasizing key reassurances ("smoothly," "quickly," "promptly") to reinforce confidence.

Pauses: Brief pauses after offering assistance or requesting details, highlighting willingness to listen and support.
"""

VOICES = [
    "ash",
    "ballad",
    "coral",
    "sage",
]

def merge_audio_files():
    audio_files = Path(SPEECH_OUTPUT_DIR).glob('*.mp3')
    audio_files = sorted(audio_files, key=lambda x: int(x.stem))
    audio_segments: list[AudioSegment] = [AudioSegment.from_file(audio_file) for audio_file in audio_files]
    silence = AudioSegment.silent(duration=SILENCE_DURATION_BETWEEN_PHRASES_MS)
    combined_audio = silence + audio_segments[0]
    for audio_segment in audio_segments[1:]:
        combined_audio += silence + audio_segment
    combined_audio += silence
    combined_audio.export(SPEECH_OUTPUT_FILE, format='mp3')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate language learning phrases and audio from verbs")
    parser.add_argument("target_language", help="Target language for learning (e.g., 'german', 'spanish', 'french')")
    args = parser.parse_args()

    target_language = args.target_language

    load_dotenv()
    client = OpenAI()

    verbs = []
    with open(VERBS_INPUT_FILE, 'r') as file:
        verbs = file.readlines()

    phrases = []
    for i, verb in enumerate(verbs):
        response = client.responses.create(
            model="gpt-5-mini-2025-08-07",
            input=PROMPT.substitute(target_language=target_language, verb=verb.strip())
        )
        phrases.append(response.output_text)
        print(f"Done verb {verb.strip()} of {i+1}/{len(verbs)}")
        print("Number of output tokens:", response.usage.output_tokens)
        print(response.output_text)

    with open(PHRASES_OUTPUT_FILE, 'w') as file:
        for phrase in phrases:
            file.write(phrase + '\n')

    if not Path(SPEECH_OUTPUT_DIR).exists():
        Path(SPEECH_OUTPUT_DIR).mkdir(parents=True)

    for i, phrase in enumerate(phrases):
        with client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice=random.choice(VOICES),
            input=phrase,
            instructions=VOICE_PROMPT,
        ) as response:
            response.stream_to_file(Path(SPEECH_OUTPUT_DIR) / f"{(i+1):04d}.mp3")
            print(f"Voiced phrase {i+1}/{len(phrases)}")

    merge_audio_files()
