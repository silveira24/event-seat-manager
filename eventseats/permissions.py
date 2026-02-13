from rest_framework import permissions

class IsSalerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        return obj.sold_by == request.user

class DenyAll(permissions.BasePermission):
    def has_permission(self, request, view):
        return False