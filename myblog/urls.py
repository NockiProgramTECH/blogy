from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet, basename='category')
router.register(r'articles', views.ArticleViewSet, basename='article')
router.register(r'medias', views.MediaViewSet, basename='media')
router.register(r'comments', views.CommentViewSet, basename='comment')
router.register(r'visitors', views.VisitorViewSet, basename='visitor')

urlpatterns = [
    path('', include(router.urls)),
]
