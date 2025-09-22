from django.contrib import admin
from . import models

# Register your models here.


@admin.register(models.UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'phone_number', 'created_at_with_seconds', 'updated_at_with_seconds')
    list_filter = ('user', 'created_at')
    search_fields = ('user', 'created_at')
    ordering = ('-created_at',)

    def created_at_with_seconds(self, obj):
        return obj.created_at.strftime('%Y-%m-%d %H:%M:%S')
    created_at_with_seconds.short_description = 'Created At'

    def updated_at_with_seconds(self, obj):
        return obj.updated_at.strftime('%Y-%m-%d %H:%M:%S')
    updated_at_with_seconds.short_description = 'Updated At'


@admin.register(models.Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('recipient', 'sender', 'title', 'message', 'created_at')
    list_filter = ('recipient', 'title', 'created_at')
    search_fields = ('recipient', 'title', 'created_at')
    ordering = ('-created_at',)


@admin.register(models.AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'created_at')
    list_filter = ('user', 'action')
    search_fields = ('user', 'action')
    ordering = ('-created_at',)
