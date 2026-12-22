from rest_framework.authentication import SessionAuthentication


class CsrfSessionAuthentication(SessionAuthentication):
    """Session auth that answers 401 (not 403) when nobody is logged in. CSRF is enforced for logged-in users."""

    def authenticate_header(self, request):
        return 'Session'
