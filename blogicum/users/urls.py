from django.urls import path

from . import views

app_name = 'users'

urlpatterns = [
    path(
        'registration/',
        views.RegistrationView.as_view(),
        name='registration',
    ),
    path(
        'profile/edit/',
        views.ProfileEditView.as_view(),
        name='profile_edit',
    ),
    path(
        'profile/<str:username>/',
        views.ProfileView.as_view(),
        name='profile',
    ),
]
