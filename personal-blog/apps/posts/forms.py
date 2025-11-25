from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'tags', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Write your post content here...'}),
            'tags': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'title': 'Post Title',
            'content': 'Content',
            'tags': 'Tags',
            'image': 'Upload Image',
        }