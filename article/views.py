from django.shortcuts import render, redirect
from django.contrib import messages

from app.models import Comment
from .models import Article
from .forms import ArticleForm
from app.forms import CommentForm

def article_list(request):
    articles = Article.objects.filter(updating=False, deleting=False)
    if request.method == 'GET':
        return render(request, 'article/article_list.html', context={'articles': articles})


def article_detail(request, subject):
    article = Article.objects.get(subject=subject)
    comments = Comment.objects.filter(article=article, is_published=True)
    if request.method == 'POST':

        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.save()
            messages.success(request, 'Comment will be show after confirmation.', 'success')
            return redirect('comments')
    else:
        form = CommentForm()

    if request.method == 'GET':
        return render(request, 'article/article_detail.html', context={'article': article, 'comments': comments, 'form': form})


# TODO user should logged in in bellow funcs...

def article_create(request):
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        form = ArticleForm(request.POST,request.FILES)
        if form.is_valid():
            cd = form.cleaned_data  # article =
            Article(avatar=cd['avatar'], subject=cd['subject'], content=cd['content'], writer=request.user).save()
            # article.writer = request.user
            # article.save()
            messages.success(request, 'Article created successfully', 'success')
            return redirect('articles')

    else:
        form = ArticleForm()

    context = {'form': form}
    return render(request, 'article/article_create.html', context)


# TODO user can update and delete his own article
def article_update(request, subject):
    article = Article.objects.get(subject=subject)
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not article.writer == request.user:
            messages.error(request, 'You are not this articles writer', 'danger')
            return redirect('articles')

        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            new_article = form.save(commit=False)

            # wait for admin
            new_article.updating = True

            new_article.save()
            messages.success(request, 'Article update after confirmation.', 'success')
            return redirect('articles')

    else:
        form = ArticleForm(instance=article)

    context = {'form': form}
    return render(request, 'article/article_create.html', context)


def article_delete(request, subject):
    article = Article.objects.get(subject=subject)
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not article.writer == request.user:
            messages.error(request, 'You are not this articles writer', 'danger')
            return redirect('articles')

        # wait for admin
        article.deleting = True
        article.save()

        messages.success(request, 'Article delete after confirmation.', 'success')
        return redirect('articles')
    context = {'article': article}
    return render(request, 'article/article_delete.html', context)
