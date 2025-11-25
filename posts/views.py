from django.views.generic import ListView, DetailView
from django.shortcuts import render, get_object_or_404
from .models import Post, Tag, Category
from django.db.models import Q

class PostListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    paginate_by = 6
    context_object_name = 'posts'

    def get_queryset(self):
        qs = Post.objects.filter(published=True)
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q) | Q(excerpt__icontains=q))
        return qs

class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/post_detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

class TagListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return Post.objects.filter(tags=tag, published=True)

class CategoryListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        cat = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Post.objects.filter(category=cat, published=True)

def search(request):
    q = request.GET.get('q', '')
    results = Post.objects.filter(Q(title__icontains=q) | Q(content__icontains=q)) if q else Post.objects.none()
    return render(request, 'posts/post_list.html', {'posts': results, 'query': q})
