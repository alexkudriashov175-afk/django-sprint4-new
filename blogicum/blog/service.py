from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone

from blog.models import Post
from core.constants import POSTS_BY_PAGE


def get_published_posts(
    queryset=None,
    filter_published=True,
    annotate_comments=False,
):
    """Вернуть посты с опциональной фильтрацией, подсчётом и сортировкой.

    filter_published=True — только опубликованные, с датой не позже now
    и опубликованной категорией.
    annotate_comments=True — добавить comment_count.
    Сортировка — от новых к старым.
    """
    if queryset is None:
        queryset = Post.objects.all()
    queryset = queryset.select_related(
        'category', 'author', 'location'
    )
    if filter_published:
        queryset = queryset.filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True,
        )
    if annotate_comments:
        queryset = queryset.annotate(comment_count=Count('comments'))
    return queryset.order_by('-pub_date')


def paginate(request, queryset, per_page=POSTS_BY_PAGE):
    """Вернуть page_obj для queryset по параметру ?page=."""
    paginator = Paginator(queryset, per_page)
    return paginator.get_page(request.GET.get('page'))
