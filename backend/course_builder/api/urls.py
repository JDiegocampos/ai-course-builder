"""
Course Builder API URLs.
"""

from django.urls import path

from .views import (
    ChatView,
    CourseDetailView,
    CourseStatusView,
    GenerateContentView,
    GenerateCourseDraftView,
    PublishCourseView,
    ModuleDetailView,
    CreateModuleView,
)

app_name = "course_builder"

urlpatterns = [

    path(
        "courses/draft/",
        GenerateCourseDraftView.as_view(),
        name="course-draft",
    ),

    path(
        "courses/<int:course_id>/",
        CourseDetailView.as_view(),
        name="course-detail",
    ),

    path(
        "courses/<int:course_id>/status/",
        CourseStatusView.as_view(),
        name="course-status",
    ),

    path(
        "courses/<int:course_id>/generate-content/",
        GenerateContentView.as_view(),
        name="generate-content",
    ),

    path(
        "courses/<int:course_id>/publish/",
        PublishCourseView.as_view(),
        name="publish-course",
    ),

    path(
        "courses/<int:course_id>/modules/",
        CreateModuleView.as_view(),
        name="create-module",
    ),

    path(
        "modules/<int:module_id>/",
        ModuleDetailView.as_view(),
        name="module-detail",
    ),

    path(
        "chat/",
        ChatView.as_view(),
        name="chat",
    ),
]