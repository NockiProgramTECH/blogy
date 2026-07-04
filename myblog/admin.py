from django.contrib import admin
from .models import Category, Article, Media, Comment, VisitorLog

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'slug', 'created_at']
    search_fields = ['name']

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ['title', 'author_name', 'category', 'is_published', 'views_count', 'created_at']
    list_filter = ['is_published', 'category', 'created_at']
    search_fields = ['title', 'content']

@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):
    list_display = ['media_type', 'article', 'uploaded_at']
    list_filter = ['media_type']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author_name', 'article', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']

@admin.register(VisitorLog)
class VisitorLogAdmin(admin.ModelAdmin):
    list_display = ['ip_address', 'path', 'visited_at']
    list_filter = ['visited_at']
