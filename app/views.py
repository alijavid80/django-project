from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Comment
from .forms import CommentForm


def home_page(request):
    return render(request, 'app/home.html', {'user':request.user.username})


def comment_list(request):
    comments = Comment.objects.filter(is_published=True)
    if request.method == 'GET':
        return render(request, 'app/comment_list.html', context={'comments': comments})


def comment_create(request):
    if request.method == 'POST':

        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.save()
            messages.success(request, 'Comment will be show after confirmation.', 'success')
            return redirect('comments')
    else:
        form = CommentForm()
    context = {'form': form}
    return render(request, 'app/comment_create.html', context)
