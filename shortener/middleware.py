import logging
from django.utils.timezone import now

logger = logging.getLogger(__name__)

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        logger.info(f"[{now()}] {request.method} {request.path} from {request.META.get('REMOTE_ADDR')}")
        response = self.get_response(request)
        logger.info(f"[{now()}] Response status: {response.status_code} for {request.method} {request.path}")           
        return response