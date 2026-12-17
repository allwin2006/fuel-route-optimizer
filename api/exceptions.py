
import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


logger = logging.getLogger(__name__)


def api_exception_handler(exc, context):
    """
    Standard JSON format for DRF errors.
    """

    response = exception_handler(exc, context)

    if response is None:
        logger.exception(
            "Unhandled API exception",
            exc_info=(type(exc), exc, exc.__traceback__),
        )
        return Response(
            {
                "success": False,
                "error": {
                    "code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                    "message": "An internal server error occurred.",
                },
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    details = response.data

    if isinstance(details, dict) and "detail" in details:
        message = str(details["detail"])
    else:
        message = "Request validation failed."

    response.data = {
        "success": False,
        "error": {
            "code": response.status_code,
            "message": message,
            "details": details,
        },
    }

    return response
