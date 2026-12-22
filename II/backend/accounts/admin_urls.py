from django.urls import path

from . import admin_views

urlpatterns = [
    path('overview/', admin_views.AccountListView.as_view()),
    path('', admin_views.AccountListView.as_view()),
    path('<uuid:user_id>/send-reset/', admin_views.SendResetView.as_view()),
    path('<uuid:user_id>/', admin_views.AccountDetailView.as_view()),
]
