"""
AI Service.

Provides a single abstraction layer for every interaction with the
Large Language Model (LLM).

Current provider:
    - Groq

The rest of the application must never communicate directly with the
provider SDK.
"""

import json
import logging
import re

from django.conf import settings
from groq import Groq

logger = logging.getLogger(__name__)


class AIService:
    """
    AI abstraction layer.
    """

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY,
        )

        self.model = settings.GROQ_MODEL

    # Course Structure

    def generate_course_structure(
        self,
        instruction: str,
    ) -> dict:
        """
        Generates the initial structure of a course.

        Returns
        -------
        dict
        """

        prompt = f"""
You are an instructional designer.

Generate an online course based on the following request.

Request:
{instruction}

Return ONLY valid JSON.

Structure:

{{
    "title": "...",
    "description": "...",
    "modules":[
        {{
            "title":"...",
            "description":"..."
        }}
    ]
}}

Rules:

- Between 5 and 8 modules.
- Professional titles.
- Descriptions between 20 and 40 words.
- Do not return markdown.
- Do not return explanations.
- Only JSON.
"""

        response = self._chat(prompt)

        return self._extract_json(response)

    # Module Content

    def generate_module_content(
        self,
        course_title: str,
        module_title: str,
        module_description: str,
    ) -> str:
        """
        Generates the educational content of a module.
        """

        prompt = f"""
You are an expert university professor.

Write the complete educational content for this module.

Course:
{course_title}

Module:
{module_title}

Description:
{module_description}

Requirements:

- Minimum 900 words.
- Maximum 1400 words.
- Use Markdown.
- Include headings.
- Include examples.
- Include bullet lists.
- Include a practical exercise.
- Include a summary.
- Do not mention AI.
"""

        return self._chat(prompt)

    # Internal Methods

    def _chat(
        self,
        prompt: str,
    ) -> str:
        """
        Sends a prompt to Groq.
        """

        try:

            completion = self.client.chat.completions.create(

                model=self.model,

                temperature=0.7,

                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an expert instructional designer."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            return completion.choices[0].message.content.strip()

        except Exception:

            logger.exception(
                "Groq request failed."
            )

            raise

    def _extract_json(
        self,
        text: str,
    ) -> dict:
        """
        Extracts JSON returned by the LLM.
        """

        try:

            return json.loads(text)

        except Exception:

            match = re.search(
                r"\{.*\}",
                text,
                re.DOTALL,
            )

            if not match:

                raise ValueError(
                    "No valid JSON returned by the AI."
                )

            return json.loads(
                match.group(0)
            )
    
    def answer_question(
        self,
        course_title: str,
        course_description: str,
        modules: str,
        question: str,
    ) -> str:
        """
        Answers questions about a generated course.
        """

        prompt = f"""
    You are an educational assistant.

    Course:
    {course_title}

    Description:
    {course_description}

    Course Material:

    {modules}

    Question:

    {question}

    Answer using only the information available in the course.
    If the answer is not contained in the course, say so clearly.
    """

        completion = self.client.chat.completions.create(

            model=self.model,

            messages=[

                {

                    "role": "user",

                    "content": prompt,

                }

            ],

            temperature=0.3,

        )

        return completion.choices[0].message.content