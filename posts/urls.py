from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostListView.as_view(), name='home'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('tag/<slug:slug>/', views.TagListView.as_view(), name='tag_posts'),
    path('category/<slug:slug>/', views.CategoryListView.as_view(), name='category_posts'),
    path('search/', views.search, name='search'),
]