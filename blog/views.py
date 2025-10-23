from django.shortcuts import render, redirect
from django.contrib import messages
from .models import BlogPost
from .forms import BlogPostForm


def home(request):
    """Display all blog posts and handle new post creation."""
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog post created successfully!')
            return redirect('home')
    else:
        form = BlogPostForm()

    blog_posts = BlogPost.objects.all()
    context = {
        'blog_posts': blog_posts,
        'form': form,
    }
    return render(request, 'blog/home.html', context)
