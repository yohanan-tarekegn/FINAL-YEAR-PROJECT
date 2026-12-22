from django.urls import path

from . import views

urlpatterns = [path('me/dashboard/', views.DashboardView.as_view())]
