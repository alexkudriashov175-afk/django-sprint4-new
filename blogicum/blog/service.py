from blog.models import Post
from core.constants import POSTS_BY_PAGE
from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone


def get_published_posts(
    queryset=None,
    filter_published=True,
    annotate_comments=False,
):
    """Вернуть посты с опциональной фильтрацией и подсчётом комментариев.

    filter_published=True — только опубликованные, с датой не позже now
    и опубликованной категорией.
    annotate_comments=True — добавить comment_count.
    """
    if queryset is None:
        queryset = Post.objects.all()
    queryset = queryset.select_related('category', 'author', 'location')
    if filter_published:
        queryset = queryset.filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True,
        )
    if annotate_comments:
        queryset = queryset.annotate(comment_count=Count('comments'))
    return queryset


def paginate(request, queryset):
    """Вернуть page_obj для queryset по параметру ?page=."""
    paginator = Paginator(queryset, POSTS_BY_PAGE)
    return paginator.get_page(request.GET.get('page'))
