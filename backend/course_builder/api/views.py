"""
API Views.

This module contains the REST endpoints exposed by the Course Builder
application.

The views are intentionally lightweight. Business logic belongs to the
application use cases.
"""

from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.views import APIView

from course_builder.models import Course, Module
from course_builder.services.task_service import TaskService
from course_builder.use_cases.update_course import UpdateCourseUseCase
from course_builder.use_cases.update_module import UpdateModuleUseCase
from course_builder.use_cases.create_module import CreateModuleUseCase
from course_builder.use_cases.delete_module import DeleteModuleUseCase
from course_builder.use_cases.generate_content import GenerateContentUseCase
from course_builder.use_cases.generate_course import GenerateCourseUseCase
from course_builder.use_cases.publish_course import PublishCourseUseCase
from course_builder.use_cases.chat import ChatUseCase

from .responses import ApiResponse
from .serializers import (
    ChatSerializer,
    CourseDetailSerializer,
    CourseGenerationSerializer,
    CourseStatusSerializer,
    CourseUpdateSerializer,
    GenerateContentSerializer,
    PublishCourseSerializer,
    ModuleCreateSerializer,
    ModuleUpdateSerializer,
)
from course_builder.repositories.course_repository import (
    CourseRepository,
)

class GenerateCourseDraftView(APIView):
    """
    Generate the initial draft of a course.

    This endpoint creates the course structure
    (title, description and modules).
    """

    def post(self, request):

        serializer = CourseGenerationSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        course = GenerateCourseUseCase().execute(
            serializer.validated_data["instruction"]
        )

        return ApiResponse.success(
            data=CourseDetailSerializer(course).data,
            http_status=status.HTTP_201_CREATED,
        )


class CourseDetailView(APIView):

    def get(self, request, course_id):

        course = CourseRepository.get(course_id)

        return ApiResponse.success(
            CourseDetailSerializer(course).data
        )

    def put(self, request, course_id):

        course = CourseRepository.get(course_id)

        serializer = CourseUpdateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        course = UpdateCourseUseCase().execute(
            course,
            serializer.validated_data,
        )

        return ApiResponse.success(
            CourseDetailSerializer(course).data
        )

class ModuleDetailView(APIView):
    """
    Update or delete a module.
    """

    def put(self, request, module_id):

        module = get_object_or_404(
            Module,
            pk=module_id,
        )

        serializer = ModuleUpdateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        module = UpdateModuleUseCase().execute(
            module,
            serializer.validated_data,
        )

        return ApiResponse.success(
            CourseDetailSerializer(
                module.course
            ).data
        )

    def delete(self, request, module_id):

        module = get_object_or_404(
            Module,
            pk=module_id,
        )

        course = module.course

        DeleteModuleUseCase().execute(
            module
        )

        return ApiResponse.success(
            CourseDetailSerializer(
                course
            ).data
        )

class CourseStatusView(APIView):
    """
    Polling endpoint.

    Used by the frontend while the course
    is being generated.
    """

    def get(self, request, course_id):

        course = CourseRepository.get(
            course_id
        )

        serializer = CourseStatusSerializer(
            course
        )

        return ApiResponse.success(
            serializer.data
        )


class GenerateContentView(APIView):
    """
    Starts content generation.

    Future implementation will generate:

    - lesson content
    - PDF
    - image
    - audio
    """

    def post(self, request, course_id):

        serializer = GenerateContentSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        course = CourseRepository.get(
            course_id
        )

        TaskService.run(
            GenerateContentUseCase().execute,
            course,
        )

        return ApiResponse.success(
            {
                "course_id": course.id,
                "status": Course.Status.GENERATING_CONTENT,
                "message": "Content generation started."
            },
            http_status=status.HTTP_202_ACCEPTED,
        )


class PublishCourseView(APIView):
    """
    Publish the generated course into Moodle.
    """

    def post(self, request, course_id):

        serializer = PublishCourseSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        course = CourseRepository.get(
            course_id
        )

        result = PublishCourseUseCase().execute(
            course
        )

        return ApiResponse.success(
            result
        )


class ChatView(APIView):
    """
    Chat endpoint.

    Receives a question from the user and
    answers using the generated course.
    """

    def post(self, request):

        serializer = ChatSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        result = ChatUseCase().execute(
            course_id=serializer.validated_data["course_id"],
            question=serializer.validated_data["question"],
        )

        return ApiResponse.success(
            result
        )
    
class CreateModuleView(APIView):
    """
    Creates a new module.
    """

    def post(
        self,
        request,
        course_id,
    ):

        course = CourseRepository.get(course_id)

        serializer = ModuleCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        module = CreateModuleUseCase().execute(
            course,
            serializer.validated_data,
        )

        return ApiResponse.success(
            CourseDetailSerializer(
                course
            ).data,
            http_status=status.HTTP_201_CREATED,
        )