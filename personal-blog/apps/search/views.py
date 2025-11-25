from django.shortcuts import render
from django.db.models import Q
from apps.posts.models import Post

def search(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Post.objects.filter(Q(title__icontains=query) | Q(content__icontains=query))
    return render(request, 'search/search_results.html', {'results': results, 'query': query})