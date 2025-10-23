from django.shortcuts import render, redirect
from django.contrib import messages
from .models import BlogPost
from .forms import BlogPostForm


def home(request):
    """Display all blog posts on the homepage"""
    posts = BlogPost.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})


def create_post(request):
    """Handle blog post creation with image and video uploads"""
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog post created successfully!')
            return redirect('home')
    else:
        form = BlogPostForm()

    return render(request, 'blog/create_post.html', {'form': form})
