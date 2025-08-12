"""
Custom Django middleware for security and content-type handling.

This module includes two middleware classes:
1. `CustomSecurityMiddleware`: Inherits from `SessionMiddleware` and adds
   XSS protection header (`X-XSS-Protection`) to the response if enabled
   in Django settings (`SECURE_BROWSER_XSS_FILTER`).

2. `CharsetMiddleware`: Middleware to ensure `Content-Type` header includes
   proper charset information (`DEFAULT_CHARSET`) for responses.

Classes:
- `CustomSecurityMiddleware`: Middleware to add XSS protection header.
- `CharsetMiddleware`: Middleware to ensure correct Content-Type with charset.

Usage:
1. Configure `CustomSecurityMiddleware` in Django settings middleware list.
   Ensure `SECURE_BROWSER_XSS_FILTER` is set to `True` to enable XSS protection.

2. Use `CharsetMiddleware` to automatically append or set `Content-Type`
   with `DEFAULT_CHARSET` if not explicitly provided in the response.

"""
from django.conf.global_settings import DEFAULT_CHARSET
from django.utils.deprecation import MiddlewareMixin


class CharsetMiddleware:
    """
    Middleware class to ensure proper Content-Type header with charset.

    Methods:
    - __init__(get_response): Initializes the middleware with get_response callable.
    - __call__(request): Processes the request to ensure Content-Type includes charset.
    """

    def __init__(self, get_response):
        """
        Initialize middleware with a callable for getting the response.

        Args:
        - get_response (callable): Callable to retrieve response for processing.
        """
        self.get_response = get_response

    def __call__(self, request):
        """
        Process the request to ensure Content-Type header includes charset.

        Args:
        - request (HttpRequest): The HTTP request object.

        Returns:
        - HttpResponse: Processed HTTP response with ensured Content-Type header.
        """
        # FORTIFY: (Web Server Misconfiguration: Insecure Content-Type Setting)
        response = self.get_response(request)
        if not response.has_header('Content-Type'):
            response['Content-Type'] = f'text/html; charset={DEFAULT_CHARSET}'
        elif 'charset' not in response['Content-Type']:
            response['Content-Type'] += f'; charset={DEFAULT_CHARSET}'
        return response


class CacheControlMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if not response.has_header('Cache-Control'):
            response['Cache-Control'] = 'no-cache, no-store, must-revalidate'

        return response


class DisableCSRF(MiddlewareMixin):
    def process_request(self, request):
        setattr(request, '_dont_enforce_csrf_checks', True)
