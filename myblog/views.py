from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import models
from django.utils import timezone
from datetime import timedelta
from .models import Category, Article, Media, Comment, VisitorLog
from .serializers import (
    CategorySerializer, ArticleListSerializer, ArticleDetailSerializer,
    MediaSerializer, CommentSerializer, VisitorLogSerializer,
    VisitorCountSerializer
)

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleDetailSerializer

    def get_queryset(self):
        qs = Article.objects.all()
        if self.action == 'list':
            published = self.request.query_params.get('published', 'true')
            if published.lower() == 'true':
                qs = qs.filter(is_published=True)
            category = self.request.query_params.get('category')
            if category:
                qs = qs.filter(category__slug=category)
            search = self.request.query_params.get('search')
            if search:
                qs = qs.filter(
                    models.Q(title__icontains=search) |
                    models.Q(content__icontains=search) |
                    models.Q(excerpt__icontains=search)
                )
        return qs

    @action(detail=True, methods=['post'])
    def increment_view(self, request, slug=None):
        article = self.get_object()
        article.views_count += 1
        article.save(update_fields=['views_count'])
        return Response({'views_count': article.views_count})

    @action(detail=False, methods=['get'])
    def popular(self, request):
        articles = self.get_queryset().filter(is_published=True).order_by('-views_count')[:5]
        serializer = ArticleListSerializer(articles, many=True, context={'request': request})
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def latest(self, request):
        articles = self.get_queryset().filter(is_published=True)[:5]
        serializer = ArticleListSerializer(articles, many=True, context={'request': request})
        return Response(serializer.data)

class MediaViewSet(viewsets.ModelViewSet):
    queryset = Media.objects.all()
    serializer_class = MediaSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = Media.objects.all()
        article_id = self.request.query_params.get('article')
        if article_id:
            qs = qs.filter(article_id=article_id)
        media_type = self.request.query_params.get('type')
        if media_type:
            qs = qs.filter(media_type=media_type)
        return qs

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = Comment.objects.all()
        article_id = self.request.query_params.get('article')
        if article_id:
            qs = qs.filter(article_id=article_id)
        if self.action == 'list':
            qs = qs.filter(parent__isnull=True)
        return qs

    def perform_create(self, serializer):
        serializer.save(is_approved=True)

class VisitorViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]

    @action(detail=False, methods=['post'])
    def log(self, request):
        serializer = VisitorLogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        days = int(request.query_params.get('days', 7))
        since = timezone.now() - timedelta(days=days)
        logs = VisitorLog.objects.filter(visited_at__gte=since)
        total_visits = logs.count()
        unique_visitors = logs.values('ip_address').distinct().count()
        serializer = VisitorCountSerializer(data={
            'total_visits': total_visits,
            'unique_visitors': unique_visitors,
        })
        serializer.is_valid()
        return Response(serializer.data)
