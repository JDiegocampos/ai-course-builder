"""
Moodle Service.

Handles communication with Moodle Web Services.

- Create categories
- Create courses
- Create sections
- Upload resources
- Publish content
"""

import requests

from django.conf import settings

from course_builder.models import Course


class MoodleService:

    def __init__(self):

        self.url = (
            f"{settings.MOODLE_URL}"
            "/webservice/rest/server.php"
        )

        self.token = settings.MOODLE_TOKEN

    def call(
        self,
        function,
        **params,
    ):

        payload = {
            "wstoken": self.token,
            "wsfunction": function,
            "moodlewsrestformat": "json",
            **params,
        }

        response = requests.post(
            self.url,
            data=payload,
            timeout=60,
        )

        print("=" * 80)
        print("STATUS:", response.status_code)
        print("HEADERS:", response.headers)
        print("BODY:")
        print(response.text)
        print("=" * 80)

        data = response.json()

        if isinstance(data, dict) and data.get("exception"):
            raise Exception(data)

        return data

    def publish_course(
        self,
        course: Course,
    ):

        result = self.call(

            "core_course_create_courses",

            **{
                "courses[0][fullname]": course.title,
                "courses[0][shortname]": f"course-{course.id}",
                "courses[0][categoryid]": settings.MOODLE_CATEGORY_ID,
                "courses[0][summary]": course.description,
            }
        )

        return result[0]["id"]