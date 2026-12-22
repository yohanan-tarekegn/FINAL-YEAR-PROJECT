from django.urls import path

from . import views

urlpatterns = [
    path('me/dashboard/', views.DashboardView.as_view()),
    path('me/profile/', views.ProfileView.as_view()),
    path('me/records/', views.RecordsView.as_view()),
    path('me/courses/', views.CoursesView.as_view()),
    path('me/progress/', views.ProgressView.as_view()),
]
