from rest_framework import serializers
from .models import PostData

class PostDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostData
        fields = ['title', 'post_body', 'created_date']