from django.contrib import admin
from .models import Post, Category, Tag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'published', 'created_on')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('published', 'category', 'tags')
    search_fields = ('title', 'content', 'excerpt')

admin.site.register(Category)
admin.site.register(Tag)
