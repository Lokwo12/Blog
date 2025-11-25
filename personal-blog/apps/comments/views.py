from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Comment
from .forms import CommentForm

def comment_list(request, post_id):
    comments = Comment.objects.filter(post_id=post_id)
    return render(request, 'comments/comment_list.html', {'comments': comments})

def add_comment(request, post_id):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post_id = post_id
            comment.save()
            messages.success(request, 'Your comment has been added!')
            return redirect('post_detail', post_id=post_id)
    else:
        form = CommentForm()
    return render(request, 'comments/comment_list.html', {'form': form})