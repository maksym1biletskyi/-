from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Article, Comment, Tag
from .forms import ArticleForm, CommentForm


# ── Статті (Articles) ──────────────────────────────────────────────────────────

def article_list(request):
    """Список усіх публічних статей з фільтрацією за тегом"""
    tag_slug = request.GET.get('tag')
    articles = Article.objects.filter(status=Article.STATUS_PUBLISHED).select_related('author')
    selected_tag = None

    if tag_slug:
        selected_tag = get_object_or_404(Tag, slug=tag_slug)
        articles = articles.filter(tags=selected_tag)

    tags = Tag.objects.all()
    return render(request, 'news/article_list.html', {
        'articles': articles,
        'tags': tags,
        'selected_tag': selected_tag,
    })


def article_detail(request, pk):
    """Детальна інформація про статтю"""
    article = get_object_or_404(Article, pk=pk)

    # Якщо чернетка — тільки автор може бачити
    if article.status == Article.STATUS_DRAFT:
        if not request.user.is_authenticated or request.user != article.author:
            return HttpResponseForbidden('Ця стаття є чернеткою.')

    comment_form = CommentForm()
    comments = article.comments.select_related('author')

    if request.method == 'POST' and request.user.is_authenticated:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()
            messages.success(request, 'Коментар додано!')
            return redirect('news:article_detail', pk=pk)

    return render(request, 'news/article_detail.html', {
        'article': article,
        'comments': comments,
        'comment_form': comment_form,
    })


@login_required
def article_create(request):
    """Створення нової статті"""
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            form.save_m2m()
            messages.success(request, 'Статтю створено!')
            return redirect('news:article_detail', pk=article.pk)
    else:
        form = ArticleForm()

    return render(request, 'news/article_form.html', {'form': form, 'action': 'Створити'})


@login_required
def article_update(request, pk):
    """Редагування статті"""
    article = get_object_or_404(Article, pk=pk)

    if article.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('Ви не можете редагувати цю статтю.')

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статтю оновлено!')
            return redirect('news:article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)

    return render(request, 'news/article_form.html', {'form': form, 'action': 'Зберегти зміни', 'article': article})


@login_required
def article_delete(request, pk):
    """Видалення статті"""
    article = get_object_or_404(Article, pk=pk)

    if article.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('Ви не можете видалити цю статтю.')

    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Статтю видалено!')
        return redirect('news:article_list')

    return render(request, 'news/article_confirm_delete.html', {'article': article})


# ── Статті користувача ─────────────────────────────────────────────────────────

def user_articles(request, username):
    """Публічні статті конкретного користувача"""
    user = get_object_or_404(User, username=username)
    articles = Article.objects.filter(author=user, status=Article.STATUS_PUBLISHED)
    return render(request, 'news/user_articles.html', {'profile_user': user, 'articles': articles})


@login_required
def my_articles(request):
    """Мої статті (включаючи чернетки)"""
    articles = Article.objects.filter(author=request.user)
    return render(request, 'news/my_articles.html', {'articles': articles})


# ── Коментарі ─────────────────────────────────────────────────────────────────

def user_comments(request, username):
    """Коментарі конкретного користувача"""
    user = get_object_or_404(User, username=username)
    comments = Comment.objects.filter(author=user).select_related('article')
    return render(request, 'news/user_comments.html', {'profile_user': user, 'comments': comments})


@login_required
def comment_delete(request, pk):
    """Видалення коментаря"""
    comment = get_object_or_404(Comment, pk=pk)

    if comment.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('Ви не можете видалити цей коментар.')

    article_pk = comment.article.pk
    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Коментар видалено!')
        return redirect('news:article_detail', pk=article_pk)

    return render(request, 'news/comment_confirm_delete.html', {'comment': comment})
