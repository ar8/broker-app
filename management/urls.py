from django.contrib import admin
from django.urls import path
from .api_views import CustomTokenObtainPairView
import management.api_views

urlpatterns = [
    path('api/v1/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path("api/v1/profiles/", management.api_views.UserProfileListView.as_view(), name="user-profiles"),
    path("api/v1/profiles/<int:id>/",  management.api_views.UserProfileDetailView.as_view(), name="user-profile-detail"),
    path("api/v1/profiles/create/", management.api_views.UserProfileCreateView.as_view(), name="create-user-profile"),
    path('api/v1/profiles/delete/<int:id>/', management.api_views.UserProfileDelete.as_view(), name='delete-user-profile'),
    path('api/v1/profiles/update/<int:id>/', management.api_views.UserProfileUpdate.as_view(), name='update-user-profile'),
]
