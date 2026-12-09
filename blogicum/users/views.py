from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DetailView, UpdateView

from .forms import ProfileEditForm

User = get_user_model()

POSTS_BY_PAGE = 10


class RegistrationView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/registration_form.html'
    success_url = reverse_lazy('blog:index')


class ProfileView(DetailView):
    model = User
    template_name = 'users/profile.html'
    context_object_name = 'profile_user'
    slug_field = 'username'
    slug_url_kwarg = 'username'

    def get_object(self, queryset=None):
        return get_object_or_404(
            User.objects.prefetch_related('posts'),
            username=self.kwargs['username'],
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_user = self.object
        if self.request.user == profile_user:
            posts = profile_user.posts.all()
        else:
            posts = profile_user.posts.filter(
                is_published=True,
                pub_date__lte=timezone.now(),
                category__is_published=True,
            )
        posts = posts.annotate(
            comment_count=Count('comments')
        ).order_by('-pub_date')
        paginator = Paginator(posts, POSTS_BY_PAGE)
        page_obj = paginator.get_page(self.request.GET.get('page'))
        context['page_obj'] = page_obj
        return context


class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileEditForm
    template_name = 'users/profile_edit.html'

    def get_object(self, queryset=None):
        return self.request.user

    def get_success_url(self):
        return reverse(
            'users:profile',
            kwargs={'username': self.request.user.username},
        )
