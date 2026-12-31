from django.urls import path

from . import password_reset, registration, views

urlpatterns = [
    path('csrf/', views.CsrfView.as_view()),
    path('login/', views.LoginView.as_view()),
    path('logout/', views.LogoutView.as_view()),
    path('password-reset/', password_reset.PasswordResetRequestView.as_view()),
    path('password-reset/confirm/', password_reset.PasswordResetConfirmView.as_view()),
    path('registration-notice/', registration.NoticeView.as_view()),
    path('register/', registration.RegisterView.as_view()),
    path('verify-email/', registration.VerifyEmailView.as_view()),
    path('resend-verification/', registration.ResendVerificationView.as_view()),
    path('me/', views.MeView.as_view()),
]
