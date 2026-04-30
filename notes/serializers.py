from rest_framework import serializers
from .models import Notes, User, Comment, Collection, Tag, FavoriteNotes, NoteShare, VersionHistory


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
        read_only_fields = ['id']


class CreateNoteSerializer(serializers.ModelSerializer):
    """Serializer for creating notes"""
    class Meta:
        model = Notes
        fields = ['id', 'title', 'content', 'notes_type', 'created_by']
        read_only_fields = ['id']
    
    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Title cannot be empty.")
        return value
    
    def validate_content(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Content cannot be empty.")
        return value


class NoteDetailSerializer(serializers.ModelSerializer):
    """Serializer for retrieving note details"""
    created_by = UserSerializer(read_only=True)
    
    class Meta:
        model = Notes
        fields = ['id', 'title', 'content', 'notes_type', 'created_by', 'created_at', 'version_number']
        read_only_fields = ['id', 'created_at', 'version_number']


class NoteListSerializer(serializers.ModelSerializer):
    """Serializer for listing notes"""
    created_by = UserSerializer(read_only=True)
    
    class Meta:
        model = Notes
        fields = ['id', 'title', 'notes_type', 'created_by', 'created_at']
        read_only_fields = ['id', 'created_at']


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for comments"""
    created_by = UserSerializer(read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'content', 'created_by', 'notes', 'parent_comment', 'created_at']
        read_only_fields = ['id', 'created_at']


class CollectionSerializer(serializers.ModelSerializer):
    """Serializer for collections"""
    created_by = UserSerializer(read_only=True)
    notes_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Collection
        fields = ['id', 'name', 'created_by', 'created_at', 'notes_count']
        read_only_fields = ['id', 'created_at']
    
    def get_notes_count(self, obj):
        return obj.notes.count()


class TagSerializer(serializers.ModelSerializer):
    """Serializer for tags"""
    class Meta:
        model = Tag
        fields = ['id', 'name']
        read_only_fields = ['id']


class FavoriteNotesSerializer(serializers.ModelSerializer):
    """Serializer for favorite notes"""
    note = NoteListSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = FavoriteNotes
        fields = ['id', 'user', 'note']
        read_only_fields = ['id']


class NoteShareSerializer(serializers.ModelSerializer):
    """Serializer for note sharing"""
    shared_with = UserSerializer(read_only=True)
    note = NoteDetailSerializer(read_only=True)
    
    class Meta:
        model = NoteShare
        fields = ['id', 'note', 'shared_with', 'role']
        read_only_fields = ['id']


class VersionHistorySerializer(serializers.ModelSerializer):
    """Serializer for version history"""
    edited_by = UserSerializer(read_only=True)
    
    class Meta:
        model = VersionHistory
        fields = ['id', 'note', 'version_number', 'content', 'title', 'edited_by', 'created_at']
        read_only_fields = ['id', 'created_at']
