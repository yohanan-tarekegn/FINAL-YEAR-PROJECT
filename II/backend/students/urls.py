from django.urls import path

from planning.student_views import AvailabilityView, ItemCreateView, StudyPlanView
from advising.student_views import AdvisingView, GuidanceView
from . import views

urlpatterns = [
    path('me/dashboard/', views.DashboardView.as_view()),
    path('me/profile/', views.ProfileView.as_view()),
    path('me/records/', views.RecordsView.as_view()),
    path('me/courses/', views.CoursesView.as_view()),
    path('me/progress/', views.ProgressView.as_view()),
    path('me/study-plan/', StudyPlanView.as_view()),
    path('me/study-plan/items/', ItemCreateView.as_view()),
    path('me/study-plan/availability/', AvailabilityView.as_view()),
    path('me/predictions/', views.PredictionsView.as_view()),
    path('me/workload/', views.WorkloadView.as_view()),
    path('me/advising/', AdvisingView.as_view()),
    path('me/advising/guidance/', GuidanceView.as_view()),
]
