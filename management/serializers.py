from rest_framework import serializers
from .models import UserProfile, Notification, AuditLog
import phonenumbers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


# -----------------------------
# UserProfile
# -----------------------------
class UserProfileSerializer(serializers.ModelSerializer):
    # add some fields validations
    profile_picture = serializers.ImageField(required=False, default=None)
    phone_number = serializers.CharField(required=True, allow_blank=False)
    address = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = UserProfile
        fields = [
            'user',
            'phone_number',
            'address',
            'profile_picture',
            'created_at',
            'updated_at',
        ]
        extra_kwargs = {
            'profile_picture': {'required': False},  # optional
        }

    def validate_address(self, value):
        if not value:
            raise serializers.ValidationError("This field is required.")
        return value

    # def validate_profile_picture(self, value):
    #     if not value:
    #         raise serializers.ValidationError("This field is required.")
    #     return value

    def validate_phone_number(self, value):
        if value:
            try:
                parsed = phonenumbers.parse(str(value), None)
                if not phonenumbers.is_valid_number(parsed):
                    raise serializers.ValidationError("Invalid phone number format.")
            except phonenumbers.NumberParseException:
                raise serializers.ValidationError("Invalid phone number.")
        return value


# -----------------------------
# NotificationSerializer
# -----------------------------
class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id',
            'recipient',
            'sender',
            'message',
            'title',
        ]
        read_only_fields = ['user', 'created_at', 'updated_at']


# -----------------------------
# AuditLogSerializer
# -----------------------------
class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = [
            'id',
            'user',
            'action',
            'path',
            'to_email',
            'from_email',
            'ip_number',
            'created_at',
        ]
        read_only_fields = ['user', 'created_at']


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Add custom claims
        token['username'] = user.username
        token['email'] = user.email
        return token
