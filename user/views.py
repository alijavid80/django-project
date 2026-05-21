from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .forms import UserRegisterForm, UserLoginForm, CheckForm
from app.models import Comment
from article.models import Article


def user_page(request):
    return render(request, 'user/user.html')


def user_register(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            messages.error(request, 'You already logged in.', 'danger')
            return redirect('register')

        form = UserRegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(cd['username'], cd['email'], cd['password'])
            user.first_name = cd['first_name']
            user.last_name = cd['last_name']
            user.is_staff = False
            user.save()
            messages.success(request, 'User registered successfully', 'success')
            return redirect('login')


    else:
        form = UserRegisterForm()

    return render(request, 'user/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            messages.error(request, 'You already logged in.', 'danger')
            return redirect('login')

        form = UserLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'logged in successfully.', 'success')
                return redirect('home')

            else:
                messages.error(request, 'username or password is wrong', 'danger')

    else:
        form = UserLoginForm()

    return render(request, 'user/login.html', {'form': form})


def user_logout(request):
    if not request.user.is_authenticated:
        messages.error(request, 'Authenticate first', 'danger')
        return redirect('login')
    logout(request)
    messages.success(request, 'logged out successfully', 'success')
    return redirect('home')


# admin jobs
# TODO is_staff should be True to bellow funcs
# urls
def waiting_comments(request):
    comments = Comment.objects.filter(is_published=False)
    if request.method == 'GET':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        return render(request, 'user/comment_list.html', context={'comments': comments})


def check_comment(request, id):
    comment = Comment.objects.get(id=id)
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        form = CheckForm(request.POST)
        if form.is_valid():
            comment.is_published = True
            comment.save()
            messages.success(request, 'Changes accepted.', 'success')
            return redirect('waiting_comments')

    else:
        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')
        form = CheckForm()

    return render(request, 'user/register.html', {'form': form})


def waiting_articles_for_updates(request):
    articles = Article.objects.filter(updating=True)
    if request.method == 'GET':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        return render(request, 'user/article_update_list.html', context={'articles': articles})


def check_article_update(request, subject):
    article = Article.objects.get(subject=subject)
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        form = CheckForm(request.POST)
        if form.is_valid():
            article.updating = False
            article.save()
            messages.success(request, 'Changes accepted.', 'success')
            return redirect('waiting_articles_for_updates')

    else:
        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')
        form = CheckForm()

    return render(request, 'user/register.html', {'form': form})


def waiting_articles_for_delete(request):
    articles = Article.objects.filter(deleting=True)
    if request.method == 'GET':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        return render(request, 'user/article_delete_list.html', context={'articles': articles})


def check_article_delete(request, subject):
    article = Article.objects.get(subject=subject)
    if request.method == 'POST':

        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')

        form = CheckForm(request.POST)
        if form.is_valid():

            article.delete()
            messages.success(request, 'Changes accepted.', 'success')
            return redirect('waiting_articles_for_delete')

    else:
        if not request.user.is_authenticated:
            messages.error(request, 'Authenticate first', 'danger')
            return redirect('login')

        if not request.user.is_staff:
            messages.error(request, 'This panel is just for admin', 'danger')
            return redirect('login')
        form = CheckForm()

    context = {'form': form}
    return render(request, 'user/register.html', context)


def admin_panel(request):
    if not request.user.is_authenticated:
        messages.error(request, 'Authenticate first', 'danger')
        return redirect('login')

    if not request.user.is_staff:
        messages.error(request, 'This panel is just for admin', 'danger')
        return redirect('login')

    return render(request, 'user/admin.html')
