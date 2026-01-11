from rest_framework.permissions import BasePermission

class CheckRolePermissions(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_role == 'client'

class HotelCreatePermissions(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_role == 'owner'

class RoomNumberPermissions(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_role == 'owner'