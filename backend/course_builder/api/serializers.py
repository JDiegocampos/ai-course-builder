"""
Serializers used by the Course Builder API.
"""

from rest_framework import serializers

from course_builder.models import (
    Course,
    Module,
)


class CourseGenerationSerializer(serializers.Serializer):
    """
    Validates the prompt submitted by the user.
    """

    instruction = serializers.CharField(
        required=True,
        allow_blank=False,
        trim_whitespace=True,
        max_length=5000,
    )


class GenerateContentSerializer(serializers.Serializer):
    """
    Reserved for future options.
    """

    class Meta:
        fields = ()


class PublishCourseSerializer(serializers.Serializer):
    """
    Empty serializer.

    Reserved for future Moodle publication options.
    """

    class Meta:
        fields = ()


class ChatSerializer(serializers.Serializer):
    """
    Validates the chat request.
    """

    course_id = serializers.IntegerField()

    question = serializers.CharField(
        allow_blank=False,
        max_length=3000,
    )


class ModuleSerializer(serializers.ModelSerializer):
    """
    Serializer for course modules.
    """

    class Meta:
        model = Module

        fields = (
            "id",
            "order",
            "title",
            "description",
            "content",
            "status",
            "pdf_file",
            "image_file",
            "audio_file",
        )

        read_only_fields = fields


class CourseSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer.
    """

    class Meta:
        model = Course

        fields = (
            "id",
            "title",
            "description",
            "status",
        )

        read_only_fields = fields


class CourseDetailSerializer(serializers.ModelSerializer):
    """
    Detailed serializer including all modules.
    """

    modules = ModuleSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Course

        fields = (
            "id",
            "instruction",
            "title",
            "description",
            "status",
            "moodle_course_id",
            "created_at",
            "updated_at",
            "modules",
        )

        read_only_fields = fields


class CourseStatusSerializer(serializers.ModelSerializer):
    """
    Serializer used by the polling endpoint.
    """

    modules = ModuleSerializer(
        many=True,
        read_only=True,
    )

    progress = serializers.SerializerMethodField()

    class Meta:
        model = Course

        fields = (
            "id",
            "status",
            "progress",
            "modules",
        )

    def get_progress(self, obj):

        modules = obj.modules.count()

        if modules == 0:
            return 0

        completed = obj.modules.filter(
            status=Module.Status.READY
        ).count()

        generating = obj.modules.filter(
            status=Module.Status.GENERATING
        ).count()

        progress = completed * 100

        if generating:

            progress += 50

        return int(progress / modules)
    
class CourseUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer used to update the editable
    information of a course.
    """

    class Meta:

        model = Course

        fields = (
            "title",
            "description",
        )


class ModuleUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer used to update the editable
    information of a module.
    """

    class Meta:

        model = Module

        fields = (
            "title",
            "description",
        )

class ModuleCreateSerializer(serializers.ModelSerializer):
    """
    Serializer used to create a new module
    inside an existing course.
    """

    class Meta:
        model = Module
        fields = (
            "title",
            "description",
        )