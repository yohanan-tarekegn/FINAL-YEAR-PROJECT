from rest_framework.permissions import BasePermission


def role_required(*roles):
    """Build a DRF permission that allows only active users holding one of the given roles.

    Every view must declare its permission; the front end's route guards are not authorization.
    """

    class HasRole(BasePermission):
        message = 'You do not have permission to perform this action.'

        def has_permission(self, request, view):
            user = request.user
            return bool(user and user.is_authenticated and user.is_active and user.role_name in roles)

    HasRole.__name__ = 'HasRole_' + '_'.join(roles)
    return HasRole
