from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('posts/', include('apps.posts.urls')),
    path('users/', include('apps.users.urls')),
    path('comments/', include('apps.comments.urls')),
    path('contact/', include('apps.contact.urls')),
    path('tags/', include('apps.tags.urls')),
    path('search/', include('apps.search.urls')),
]