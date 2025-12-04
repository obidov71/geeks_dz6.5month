from rest_framework import serializers
from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    likes = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'article', 'username', 'message', 'likes', 'created_at']
    
    def validate_message(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Message cannot be empty.")
        return value