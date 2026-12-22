from django.urls import path

from . import password_reset, views

urlpatterns = [
    path('csrf/', views.CsrfView.as_view()),
    path('login/', views.LoginView.as_view()),
    path('logout/', views.LogoutView.as_view()),
    path('password-reset/', password_reset.PasswordResetRequestView.as_view()),
    path('password-reset/confirm/', password_reset.PasswordResetConfirmView.as_view()),
    path('me/', views.MeView.as_view()),
]
