from django.urls import include, path

from blog import views
from users.views import ProfileEditView, ProfileView

app_name = 'blog'

posts_urls = [
    path(
        'create/',
        views.PostCreateView.as_view(),
        name='create_post',
    ),
    path(
        '<int:post_id>/edit/',
        views.PostUpdateView.as_view(),
        name='edit_post',
    ),
    path(
        '<int:post_id>/delete/',
        views.PostDeleteView.as_view(),
        name='delete_post',
    ),
    path(
        '<int:post_id>/comment/',
        views.CommentCreateView.as_view(),
        name='add_comment',
    ),
    path(
        '<int:post_id>/edit_comment/<int:comment_id>/',
        views.CommentUpdateView.as_view(),
        name='edit_comment',
    ),
    path(
        '<int:post_id>/delete_comment/<int:comment_id>/',
        views.CommentDeleteView.as_view(),
        name='delete_comment',
    ),
    path(
        '<int:post_id>/',
        views.post_detail,
        name='post_detail',
    ),
]

urlpatterns = [
    path('', views.index, name='index'),
    path(
        'category/<slug:category_slug>/',
        views.category_posts,
        name='category_posts',
    ),
    path(
        'profile/edit/',
        ProfileEditView.as_view(),
        name='edit_profile',
    ),
    path(
        'profile/<str:username>/',
        ProfileView.as_view(),
        name='profile',
    ),
    path('posts/', include(posts_urls)),
]
