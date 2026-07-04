from rest_framework import serializers
from .models import Category, Article, Media, Comment, VisitorLog

class CloudinaryUrlField(serializers.Field):
    def to_representation(self, value):
        if not value:
            return None
        if hasattr(value, 'url'):
            return value.url
        return str(value)

    def to_internal_value(self, data):
        return data

class CategorySerializer(serializers.ModelSerializer):
    articles_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'created_at', 'articles_count']
        read_only_fields = ['created_at']

    def get_articles_count(self, obj):
        return obj.articles.filter(is_published=True).count()

class MediaSerializer(serializers.ModelSerializer):
    file = CloudinaryUrlField()

    class Meta:
        model = Media
        fields = ['id', 'article', 'file', 'media_type', 'uploaded_at']
        read_only_fields = ['uploaded_at']

class CommentSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            'id', 'article', 'parent', 'author_name',
            'content', 'is_approved', 'created_at', 'replies'
        ]
        read_only_fields = ['created_at', 'is_approved']

    def get_replies(self, obj):
        replies = obj.replies.filter(is_approved=True)
        return CommentSerializer(replies, many=True, context=self.context).data

class ArticleListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    comments_count = serializers.SerializerMethodField()
    featured_image = CloudinaryUrlField()

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'excerpt', 'featured_image',
            'category', 'category_name', 'author_name',
            'is_published', 'views_count', 'comments_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['views_count', 'created_at', 'updated_at']

    def get_comments_count(self, obj):
        return obj.comments.filter(is_approved=True).count()

class ArticleDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    comments = serializers.SerializerMethodField()
    medias = MediaSerializer(many=True, read_only=True)
    featured_image = CloudinaryUrlField()

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'content', 'excerpt',
            'featured_image', 'category', 'category_name',
            'author_name', 'is_published', 'views_count',
            'comments', 'medias', 'created_at', 'updated_at'
        ]
        read_only_fields = ['views_count', 'created_at', 'updated_at']

    def get_comments(self, obj):
        comments = obj.comments.filter(parent__isnull=True, is_approved=True)
        return CommentSerializer(comments, many=True, context=self.context).data

class VisitorLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitorLog
        fields = ['id', 'ip_address', 'user_agent', 'path', 'visited_at']
        read_only_fields = ['visited_at']

class VisitorCountSerializer(serializers.Serializer):
    total_visits = serializers.IntegerField()
    unique_visitors = serializers.IntegerField()
