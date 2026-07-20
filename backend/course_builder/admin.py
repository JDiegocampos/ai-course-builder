from django.contrib import admin

from .models import Course, Module


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "status",
        "created_at",
        "updated_at",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "title",
        "instruction",
    )

    inlines = [
        ModuleInline
    ]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "course",
        "order",
        "status",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "title",
    )