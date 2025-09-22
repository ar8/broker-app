from django.db import models
from django.conf import settings
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import validate_email, validate_ipv46_address


# -----------------------------
# UserProfile
# -----------------------------
class UserProfile(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone_number = PhoneNumberField(unique=True, null=True, blank=True)
    address = models.TextField()
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    class Meta:
        verbose_name_plural = "User Profiles"
        db_table = "user_profile"


# -----------------------------
# Notification
# -----------------------------
class Notification(models.Model):
    id = models.BigAutoField(primary_key=True)
    recipient = models.EmailField()  # 'to' field with email validation
    sender = models.EmailField()     # 'from' field with email validation
    message = models.TextField()
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "notification"


# -----------------------------
# AuditLog
# -----------------------------
class AuditLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="audit_logs"
    )
    action = models.CharField(max_length=255)
    path = models.CharField(max_length=500)
    ip_number = models.GenericIPAddressField(
        protocol="both", unpack_ipv4=True, validators=[validate_ipv46_address]
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.created_at}] {self.user} - {self.action} ({self.ip_number})"

    class Meta:
        db_table = "audit_log"
        ordering = ["-created_at"]   # newest logs first
        indexes = [
            models.Index(fields=["user"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["ip_number"]),
        ]
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"