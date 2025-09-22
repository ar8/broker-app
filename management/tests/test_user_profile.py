from rest_framework.test import APITestCase

from management.models import UserProfile
from management.serializers import UserProfileSerializer
from django.contrib.auth.models import User


class UserProfileTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testcaseuser", password="password123")
        self.user_profile = UserProfile.objects.create(
            user=self.user,
            phone_number="1234567890",
            address="123 Main St"
        )
        self.serializer = UserProfileSerializer(instance=self.user_profile)
        self.client.force_authenticate(user=self.user_profile.user)

    def test_get_user_profile_by_id(self):
        response = self.client.get(f'/management/api/v1/profiles/{self.user_profile.id}/')
        self.assertEqual(response.status_code, 200)

    def test_get_all_user_profiles(self):
        response = self.client.get('/management/api/v1/profiles/')
        self.assertEqual(response.status_code, 200)
        self.assertGreater(len(response.data), 0)

    def test_create_user_profile(self):
        data = {
            'user': self.user.id,
            'phone_number': '+50377420215',
            'address': '456 Elm St'
        }
        # print("Creating user profile with data:", data)
        response = self.client.post('/management/api/v1/profiles/create/', data, format='json')
        print(response.data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(UserProfile.objects.count(), 2)

    def test_update_user_profile(self):
        data = {
            'user': self.user.id,
            'phone_number': '+50377420215',
            'address': '789 Oak St'
        }
        response = self.client.put(f'/management/api/v1/profiles/update/{self.user_profile.id}/', data, format='json')
        self.assertEqual(response.status_code, 200)
        self.user_profile.refresh_from_db()
        self.assertEqual(self.user_profile.phone_number, '+50377420215')
        self.assertEqual(self.user_profile.address, '789 Oak St')

    def test_delete_user_profile(self):
        response = self.client.delete(f'/management/api/v1/profiles/delete/{self.user_profile.id}/')
        self.assertEqual(response.status_code, 204)
        self.assertEqual(UserProfile.objects.count(), 0)
        self.assertFalse(UserProfile.objects.filter(id=self.user_profile.id).exists())
