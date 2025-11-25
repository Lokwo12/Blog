from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from apps.comments.models import Comment
from apps.comments.forms import CommentForm

def home(request):
    posts = Post.objects.all().order_by('-created_at')[:5]  # Get the latest 5 posts
    return render(request, 'core/home.html', {'posts': posts})

def about(request):
    return render(request, 'core/about.html')

@login_required
def user_profile(request):
    return render(request, 'registration/profile.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:home')
    else:
        form = ContactForm()
    return render(request, 'contact/contact.html', {'form': form})

def post_detail(request, post_id):
    post = Post.objects.get(id=post_id)
    comments = Comment.objects.filter(post=post)
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('posts:post_detail', post_id=post.id)
    else:
        comment_form = CommentForm()
    return render(request, 'posts/post_detail.html', {'post': post, 'comments': comments, 'comment_form': comment_form})