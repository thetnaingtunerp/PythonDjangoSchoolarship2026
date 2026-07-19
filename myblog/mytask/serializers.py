from rest_framework import serializers
from django.contrib.auth.models import User
from .models import PostData

class PostDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostData
        fields = ['title', 'post_body', 'created_date']


class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["username", "email", "password", "first_name", "last_name"]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)