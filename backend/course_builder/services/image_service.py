"""
Image Service.

Generates an illustrative image for a course module.

Implementation
--------------
- Uses Pollinations AI to generate an image from a prompt.
- Downloads the generated image.
- Stores it inside MEDIA_ROOT/images.
- If the external service is unavailable, a placeholder image
  is generated locally to keep the workflow running.
"""

from pathlib import Path
from urllib.parse import quote

import requests

from django.core.files import File

from django.conf import settings

from PIL import Image, ImageDraw, ImageFont

from course_builder.models import Module


class ImageService:
    """
    Generates illustrative images for modules.
    """

    BASE_URL = "https://image.pollinations.ai/prompt"

    def generate(
        self,
        module: Module,
    ) -> str:
        """
        Generates an image for a module.

        Parameters
        ----------
        module : Module

        Returns
        -------
        str
            Relative media path.
        """

        images_dir = Path(settings.MEDIA_ROOT) / "images"
        images_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        filename = f"module_{module.id}.png"

        file_path = images_dir / filename

        prompt = (
            f"Educational illustration about {module.title}. "
            f"{module.description}. "
            f"Modern flat design, colorful, clean background, "
            f"high quality, no text."
        )

        try:

            url = (
                f"{self.BASE_URL}/"
                f"{quote(prompt)}"
                "?width=1024"
                "&height=768"
                "&seed=42"
                "&model=flux"
            )

            response = requests.get(
                url,
                timeout=60,
            )

            response.raise_for_status()

            with open(file_path, "wb") as image_file:
                image_file.write(
                    response.content
                )

        except Exception:

            self._generate_placeholder(
                file_path=file_path,
                module=module,
            )

        with open(file_path, "rb") as image:

            module.image_file.save(
                filename,
                File(image),
                save=False,
            )

        return module.image_file

    def _generate_placeholder(
        self,
        file_path: Path,
        module: Module,
    ):
        """
        Generates a local placeholder image if
        the AI service is unavailable.
        """

        image = Image.new(
            "RGB",
            (1024, 768),
            color=(245, 247, 250),
        )

        draw = ImageDraw.Draw(image)

        try:
            title_font = ImageFont.truetype(
                "arial.ttf",
                42,
            )
            text_font = ImageFont.truetype(
                "arial.ttf",
                28,
            )
        except Exception:
            title_font = ImageFont.load_default()
            text_font = ImageFont.load_default()

        draw.text(
            (60, 80),
            module.title,
            fill=(30, 30, 30),
            font=title_font,
        )

        draw.text(
            (60, 170),
            module.description,
            fill=(70, 70, 70),
            font=text_font,
        )

        draw.text(
            (60, 700),
            "AI Course Builder",
            fill=(120, 120, 120),
            font=text_font,
        )

        image.save(file_path)