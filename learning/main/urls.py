from django.urls import path
from .views import blog_posts,like_post,dislike_post

urlpatterns = [
    path("",blog_posts),
    path("",like_post),
    path("",dislike_post)
]