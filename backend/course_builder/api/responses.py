"""
Standard API response helpers.

This module centralizes all API responses to ensure a consistent
contract between the backend and the frontend.
"""

from rest_framework import status
from rest_framework.response import Response


class ApiResponse:
    """
    Utility class for building consistent HTTP responses.
    """

    @staticmethod
    def success(data=None, http_status=status.HTTP_200_OK):
        return Response(
            {
                "success": True,
                "data": data,
            },
            status=http_status,
        )

    @staticmethod
    def error(
        message,
        errors=None,
        http_status=status.HTTP_400_BAD_REQUEST,
    ):
        return Response(
            {
                "success": False,
                "message": message,
                "errors": errors,
            },
            status=http_status,
        )