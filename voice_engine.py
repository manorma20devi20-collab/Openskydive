import asyncio
import os
import tempfile
from pathlib import Path

import edge_tts

from api_router import router


class NexoraVoice:

    VOICES = {
        "hindi_male": "hi-IN-MadhurNeural",
        "hindi_female": "hi-IN-SwaraNeural",
        "english": "en-US-AndrewNeural"
    }

    def __init__(self):

        self.voice = os.getenv(
            "DEFAULT_VOICE",
            self.VOICES["hindi_male"]
        )

        self.rate = "+0%"
        self.volume = "+0%"
        self.pitch = "+0Hz"

    def set_voice(self, voice: str):

        if voice not in self.VOICES.values():
            raise ValueError("Unsupported voice")

        self.voice = voice

    async def generate_speech(
        self,
        text: str,
        output_file: str
    ):

        if not text.strip():
            raise ValueError("Speech text cannot be empty")

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
            rate=self.rate,
            volume=self.volume,
            pitch=self.pitch
        )

        await communicate.save(output_file)

        return output_file

    async def speech_bytes(self, text: str):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
            rate=self.rate,
            volume=self.volume,
            pitch=self.pitch
        )

        audio = bytearray()

        async for chunk in communicate.stream():

            if chunk["type"] == "audio":

                audio.extend(chunk["data"])

        return bytes(audio)

    async def transcribe_audio(
        self,
        audio_path: str,
        language: str = "hi"
    ):

        return await router.transcribe(
            audio_path,
            language
        )

    async def transcribe_temporary_audio(
        self,
        audio_bytes: bytes,
        language: str = "hi",
        suffix: str = ".webm"
    ):

        temporary_path = None

        try:

            with tempfile.NamedTemporaryFile(
                suffix=suffix,
                delete=False
            ) as temporary:

                temporary.write(audio_bytes)

                temporary_path = temporary.name

            return await self.transcribe_audio(
                temporary_path,
                language
            )

        finally:

            if temporary_path:

                Path(temporary_path).unlink(
                    missing_ok=True
                )


voice = NexoraVoice()


async def speak(text: str):

    return await voice.speech_bytes(text)