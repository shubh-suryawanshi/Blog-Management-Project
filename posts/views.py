from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm

# Create your views here.

def post_list(request):
    search_query = request.GET.get('search', '')
    posts = Post.objects.all().order_by('-published_date')

    if search_query:
        posts = posts.filter(title__icontains=search_query)

    return render(request, 'posts/post_list.html', {'posts': posts})


def post_create(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('post_list')
    return render(request, 'posts/post_form.html', {'form': form})

def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = PostForm(request.POST or None, instance=post)

    if form.is_valid():
        form.save()
        return redirect('post_list')
    return render(request, 'posts/post_form.html', {'form': form})

def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('post_list')

