from blog.forms import CommentForm, PostForm
from blog.mixins import AuthorRequiredMixin, CommentAuthorRequiredMixin
from blog.models import Category, Comment, Post
from blog.service import get_published_posts, paginate
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, UpdateView


def index(request):
    """Главная страница: пагинация по POSTS_BY_PAGE."""
    posts = get_published_posts(annotate_comments=True)
    return render(request, 'blog/index.html', {
        'page_obj': paginate(request, posts),
    })


def category_posts(request, category_slug):
    """Страница категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    posts = get_published_posts(
        queryset=category.posts.all(),
        annotate_comments=True,
    )
    return render(request, 'blog/category.html', {
        'category': category,
        'page_obj': paginate(request, posts),
    })


def post_detail(request, post_id):
    """Детальная страница публикации."""
    post = get_object_or_404(
        Post.objects.select_related('author', 'category', 'location'),
        pk=post_id,
    )
    if post.author != request.user and (
        not post.is_published
        or post.pub_date > timezone.now()
        or not post.category.is_published
    ):
        raise Http404

    comments = post.comments.select_related('author').all()
    form = CommentForm()
    return render(request, 'blog/detail.html', {
        'post': post,
        'comments': comments,
        'form': form,
    })


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return self.request.user.get_absolute_url() if hasattr(
            self.request.user, 'get_absolute_url'
        ) else f'/profile/{self.request.user.username}/'


class PostUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create.html'
    pk_url_kwarg = 'post_id'
    # get_success_url не нужен: сработает Post.get_absolute_url()


class PostDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/create.html'
    pk_url_kwarg = 'post_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = PostForm(instance=self.object)
        return context

    def get_success_url(self):
        return f'/profile/{self.request.user.username}/'


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'blog/comment_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.post = get_object_or_404(
            Post, pk=self.kwargs['post_id']
        )
        return super().form_valid(form)

    def get_success_url(self):
        return self.object.post.get_absolute_url()


class CommentUpdateView(
    LoginRequiredMixin,
    CommentAuthorRequiredMixin,
    UpdateView,
):
    model = Comment
    form_class = CommentForm
    template_name = 'blog/comment_form.html'
    pk_url_kwarg = 'comment_id'

    def get_object(self, queryset=None):
        return get_object_or_404(
            Comment,
            pk=self.kwargs['comment_id'],
            post_id=self.kwargs['post_id'],
        )

    def get_success_url(self):
        return self.object.post.get_absolute_url()


class CommentDeleteView(
    LoginRequiredMixin,
    CommentAuthorRequiredMixin,
    DeleteView,
):
    model = Comment
    template_name = 'blog/comment.html'
    pk_url_kwarg = 'comment_id'

    def get_object(self, queryset=None):
        return get_object_or_404(
            Comment,
            pk=self.kwargs['comment_id'],
            post_id=self.kwargs['post_id'],
        )

    def get_success_url(self):
        return self.object.post.get_absolute_url()
