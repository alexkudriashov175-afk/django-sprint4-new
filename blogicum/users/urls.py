from django.urls import path
from users import views

app_name = 'users'

urlpatterns = [
    path(
        'registration/',
        views.RegistrationView.as_view(),
        name='registration',
    ),
]
