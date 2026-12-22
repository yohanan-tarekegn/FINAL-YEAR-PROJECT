from django.urls import path

from advising.student_views import AdvisingView, GuidanceView
from . import views

urlpatterns = [
    path('me/dashboard/', views.DashboardView.as_view()),
    path('me/profile/', views.ProfileView.as_view()),
    path('me/records/', views.RecordsView.as_view()),
    path('me/courses/', views.CoursesView.as_view()),
    path('me/progress/', views.ProgressView.as_view()),
    path('me/workload/', views.WorkloadView.as_view()),
    path('me/advising/', AdvisingView.as_view()),
    path('me/advising/guidance/', GuidanceView.as_view()),
]
