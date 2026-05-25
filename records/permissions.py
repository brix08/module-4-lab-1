from rest_framework.permissions import BasePermission

class IsAdminGroup(BasePermission):
    """Only users in the 'Admin' group."""
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Admin').exists()

class IsAdminOrFaculty(BasePermission):
    """Users in 'Admin' or 'Faculty' groups."""
    def has_permission(self, request, view):
        return request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()

class IsOwnerOrAdminOrFaculty(BasePermission):
    """Object-level: students can only see their own record."""
    def has_object_permission(self, request, view, obj):
        if request.user.groups.filter(name__in=['Admin', 'Faculty']).exists():
            return True
        return obj.owner == request.user