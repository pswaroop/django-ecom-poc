from django.shortcuts import redirect

class AuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Paths that don't require authentication
        exempt_paths = ['/login/', '/signup/']
        if not request.session.get('customer') and request.path not in exempt_paths:
            return redirect('/login/')
        response = self.get_response(request)
        return response
