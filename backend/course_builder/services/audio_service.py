"""
Audio Service.

Generates narrated audio using Microsoft Edge TTS.

Responsibilities
----------------
- Produce a valid WAV file.
- Store it using Django Storage.
"""

import asyncio
import os
import tempfile
import re
from langdetect import detect

from django.core.files import File

import edge_tts


class AudioService:

    VOICE = "es-ES-AlvaroNeural"

    async def _generate_audio(self, text: str, output: str):

        voice = self._voice_for_language(text)

        communicate = edge_tts.Communicate(
            text=text,
            voice=voice,
        )

        await communicate.save(output)

    def generate(self, module):

        text = self._prepare_text(module.content)

        if not text:
            return None

        # Edge TTS admite máximo ~5000 caracteres
        text = text[:4500]

        with tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False,
        ) as tmp:

            filename = tmp.name

        asyncio.run(
            self._generate_audio(
                text,
                filename,
            )
        )

        with open(filename, "rb") as audio:

            module.audio_file.save(
                f"module_{module.id}.mp3",
                File(audio),
                save=False,
            )

        os.remove(filename)

        return module.audio_file
    
    def _prepare_text(self, text: str) -> str:

        # Eliminar bloques de código
        text = re.sub(
            r"```.*?```",
            "",
            text,
            flags=re.DOTALL,
        )

        # Eliminar código inline
        text = re.sub(
            r"`([^`]*)`",
            r"\1",
            text,
        )

        # Encabezados
        text = re.sub(
            r"^#{1,6}\s*",
            "",
            text,
            flags=re.MULTILINE,
        )

        # Negritas
        text = re.sub(
            r"\*\*(.*?)\*\*",
            r"\1",
            text,
        )

        # Cursivas
        text = re.sub(
            r"\*(.*?)\*",
            r"\1",
            text,
        )

        # Links markdown
        text = re.sub(
            r"\[(.*?)\]\((.*?)\)",
            r"\1",
            text,
        )

        # Listas
        text = re.sub(
            r"^\s*[-*+]\s+",
            "",
            text,
            flags=re.MULTILINE,
        )

        # Listas numeradas
        text = re.sub(
            r"^\d+\.\s+",
            "",
            text,
            flags=re.MULTILINE,
        )

        # Líneas vacías
        text = re.sub(
            r"\n{2,}",
            "\n",
            text,
        )

        return text.strip()
    
    def _voice_for_language(self, text):

        try:

            language = detect(text)

        except Exception:

            language = "es"

        voices = {

            "es": "es-ES-AlvaroNeural",

            "en": "en-US-AndrewNeural",

            "fr": "fr-FR-HenriNeural",

            "de": "de-DE-ConradNeural",

            "it": "it-IT-DiegoNeural",

            "pt": "pt-BR-AntonioNeural",

        }

        return voices.get(
            language,
            "es-ES-AlvaroNeural",
        )