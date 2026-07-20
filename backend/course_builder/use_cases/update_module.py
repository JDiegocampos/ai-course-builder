"""
Update Module Use Case.

Allows editing an existing module before the
content generation process starts.
"""

from django.db import transaction

from course_builder.models import Module


class UpdateModuleUseCase:
    """
    Updates the editable fields of a module.
    """

    @transaction.atomic
    def execute(
        self,
        module: Module,
        data: dict,
    ) -> Module:
        """
        Updates a module.

        Parameters
        ----------
        module:
            Module instance.

        data:
            Validated serializer data.
        """

        module.title = data["title"]
        module.description = data["description"]

        module.save(
            update_fields=[
                "title",
                "description",
            ]
        )

        return module