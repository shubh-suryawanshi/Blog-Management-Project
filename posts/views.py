from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm

# LIST + SEARCH
def post_list(request):
    search_query = request.GET.get('search', '')

    posts = Post.objects.all().order_by('-published_date')
    featured_posts = Post.objects.filter(is_featured=True)

    if search_query:
        posts = posts.filter(title__icontains=search_query)

    return render(request, 'posts/post_list.html', {
        'posts': posts,
        'featured_posts': featured_posts
    })

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})


# CREATE
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()

    return render(request, 'posts/post_form.html', {'form': form})


# UPDATE
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/post_form.html', {'form': form})


# DELETE (safe version)
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    # If user confirms deletion
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    # Show confirmation page first
    return render(request, 'posts/post_confirm_delete.html', {'post': post})