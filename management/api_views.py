from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, DestroyAPIView, RetrieveUpdateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import LimitOffsetPagination, PageNumberPagination
from .serializers import UserProfileSerializer
from .serializers import CustomTokenObtainPairSerializer
from .models import UserProfile
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.cache import cache
from django.contrib.auth import get_user_model


class CustomTokenObtainPairView(TokenObtainPairView):
    # get Bearer token
    serializer_class = CustomTokenObtainPairSerializer


# -----------------------------
# UserProfile API
# -----------------------------
class UserProfilePagination(LimitOffsetPagination, PageNumberPagination):
    """
    /api/v1/profiles/?page=2 => get page 2
    /api/v1/profiles/?page=3&page_size=5 => page 3, with 5 results per page
    /api/v1/profiles/?limit=5&offset=10 => skip 10, return 5
    """
    default_limit = 10
    page_size_query_param = 'page_size'
    max_limit = 100
    page_size = 10
    page_query_param = 'page'
    limit_query_param = 'limit'
    offset_query_param = 'offset'
    max_page_size = 100


class UserProfileListView(ListAPIView):
    """
    get all user's profiles
    browser: http://127.0.0.1:8000/management/api/v1/profiles/
    """

    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = UserProfilePagination
    filter_backends = (DjangoFilterBackend, SearchFilter,)
    filterset_fields = ('phone_number', 'user__username',)
    search_fields = ('user__username', 'user__email', 'phone_number',)

    def get_queryset(self):
        user_email = self.request.query_params.get('email', None)
        if user_email is None:
            return super().get_queryset()
        else:
            queryset = UserProfile.objects.all()
            queryset = queryset.filter(user__email=user_email)
        return queryset


class UserProfileDetailView(RetrieveAPIView):
    """
    get a user profile by id
    browser: http://127.0.0.1:8000/management/api/v1/profiles/<id>/
    """ 
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'

    def get_object(self):
        user_profile = cache.get('user_profile_data_{}'.format(self.kwargs['id']))
        if not user_profile:
            user_profile = super().get_object()
            cache.set('user_profile_data_{}'.format(user_profile.id), self.serializer_class(user_profile).data, timeout=60*60*24)
        return user_profile

class UserProfileCreateView(CreateAPIView):
    """
     create a user profiles by using serializer, more elegant way
    browser: http://127.0.0.1:8000/management/api/v1/profiles/create/
    """
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # Get user from request data, fallback to authenticated user
        user_id = self.request.data.get('user')
        User = get_user_model()
        if user_id:
            try:
                userObj = User.objects.get(id=user_id)
                serializer.save(user=userObj)
                cache.set('user_profile_data_{}'.format(userObj.id), serializer.data, timeout=60*60*24)
            except User.DoesNotExist:
                raise serializer.ValidationError({"user": "User not found."})


class UserProfileDelete(DestroyAPIView):
    """
    delete a user profile by id
    browser: http://127.0.0.1:8000/management/api/v1/profiles/delete/<id>/
    """

    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'

    def delete(self, request, *args, **kwargs):
        # delete the cache
        cache.delete('user_profile_data_{}'.format(kwargs['id']))
        return super().delete(request, *args, **kwargs)


class UserProfileUpdate(RetrieveUpdateAPIView):
    """
    update a user profile by id
    browser PATCH/PUT: http://127.0.0.1:8000/management/api/v1/profiles/update/<id>/
    """
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'

    def perform_update(self, serializer):
        super().perform_update(serializer)
        cache.set('user_profile_data_{}'.format(self.request.user.id), serializer.data, timeout=60*60*24)


# -----------------------------
# Notification API
# -----------------------------


# -----------------------------
# AuditLog API
# -----------------------------