from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Post
from .forms import PostForm, PostFilterForm


def apply_filters(queryset, form):
    """Apply filter and search parameters to a queryset."""
    if not form.is_valid():
        return queryset

    sort = form.cleaned_data.get('sort', 'newest')
    media = form.cleaned_data.get('media', 'all')
    author = form.cleaned_data.get('author', '')
    search = form.cleaned_data.get('search', '')

    # Sorting
    if sort == 'oldest':
        queryset = queryset.order_by('created_at')
    else:
        queryset = queryset.order_by('-created_at')

    # Media filter
    if media == 'images':
        queryset = queryset.exclude(image='').exclude(image__isnull=True)
    elif media == 'text':
        queryset = queryset.filter(Q(image='') | Q(image__isnull=True))

    # Author filter
    if author:
        queryset = queryset.filter(author__username__icontains=author)

    # Keyword search
    if search:
        queryset = queryset.filter(content__icontains=search)

    return queryset


@login_required
def home(request):
    """Global feed with all posts, filtering, and search."""
    posts = Post.objects.select_related('author').all()
    form = PostFilterForm(request.GET or None)
    posts = apply_filters(posts, form)

    return render(request, 'posts/home.html', {
        'posts': posts,
        'form': form,
        'total_count': posts.count(),
    })


@login_required
def profile(request, username=None):
    """Profile page: shows a specific user's posts."""
    if username:
        profile_user = get_object_or_404(User, username=username)
    else:
        profile_user = request.user

    posts = Post.objects.filter(author=profile_user).select_related('author')
    form = PostFilterForm(request.GET or None)

    # On profile page, only sort and media filters apply (author filter is fixed)
    if form.is_valid():
        sort = form.cleaned_data.get('sort', 'newest')
        media = form.cleaned_data.get('media', 'all')
        search = form.cleaned_data.get('search', '')

        if sort == 'oldest':
            posts = posts.order_by('created_at')
        else:
            posts = posts.order_by('-created_at')

        if media == 'images':
            posts = posts.exclude(image='').exclude(image__isnull=True)
        elif media == 'text':
            posts = posts.filter(Q(image='') | Q(image__isnull=True))

        if search:
            posts = posts.filter(content__icontains=search)

    return render(request, 'posts/profile.html', {
        'posts': posts,
        'form': form,
        'profile_user': profile_user,
        'total_count': posts.count(),
    })


@login_required
def post_create(request):
    """Create a new post."""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'posts/post_form.html', {'form': form, 'action': 'Create'})


@login_required
def post_edit(request, pk):
    """Edit an existing post (owner only)."""
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('home')
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/post_form.html', {'form': form, 'action': 'Edit', 'post': post})


@login_required
def post_delete(request, pk):
    """Delete a post (owner only)."""
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('home')

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully!')
        return redirect('home')

    return render(request, 'posts/post_confirm_delete.html', {'post': post})
