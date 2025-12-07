from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .models import BlogPost
from .forms import BlogPostForm, BlogPostEditForm


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def home(request):
    posts = BlogPost.objects.all()
    return render(request, 'blogs/home.html', {'posts': posts})


@login_required
def post_detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blogs/post_detail.html', {'post': post})


@login_required
def new_post(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.author = request.user
            new_post.save()
            messages.success(request, 'Запись успешно создана!')
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'blogs/new_post.html', {'form': form})


@login_required
def edit_post(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)

    if post.author != request.user:
        messages.error(request, 'Вы не можете редактировать эту запись!')
        return redirect('home')

    if request.method == 'POST':
        form = BlogPostEditForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись успешно обновлена!')
            return redirect('post_detail', pk=post.pk)
    else:
        form = BlogPostEditForm(instance=post)

    return render(request, 'blogs/edit_post.html', {'form': form, 'post': post})


@login_required
def my_posts(request):
    posts = BlogPost.objects.filter(author=request.user)
    return render(request, 'blogs/my_posts.html', {'posts': posts})