from django.urls import path
from .views import PostListView,PostArticle
urlpatterns = [
    path('',PostListView.as_view(),name='post_list'),
    path('<int:pk>',PostArticle.as_view(),name='post_detail'),
]
