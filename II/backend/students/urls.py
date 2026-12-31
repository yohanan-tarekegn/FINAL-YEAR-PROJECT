from django.urls import include, path

from planning.advice_views import AdviceView
from predictions.views import PredictionsView
from planning.student_views import AvailabilityView, ItemCreateView, StudyPlanView
from . import entry, views
from .history import HistoryView

urlpatterns = [
    path('me/selection/', include('selection.urls')),
    path('me/dashboard/', views.DashboardView.as_view()),
    path('me/profile/', views.ProfileView.as_view()),
    path('me/academic-data/', entry.AcademicDataView.as_view()),
    path('me/programme/', entry.ProgrammeView.as_view()),
    path('me/courses/', entry.CoursesView.as_view()),
    path('me/courses/<uuid:pk>/', entry.CourseView.as_view()),
    path('me/courses/<uuid:pk>/marks/', entry.MarksView.as_view()),
    path('me/marks/<uuid:pk>/', entry.MarkView.as_view()),
    path('me/semester-results/', entry.ResultsView.as_view()),
    path('me/semester-results/<uuid:pk>/', entry.ResultView.as_view()),
    path('me/external-factors/', entry.FactorsView.as_view()),
    path('me/external-factors/<uuid:pk>/', entry.FactorView.as_view()),
    path('me/progress/download/', views.ProgressDownloadView.as_view()),
    path('me/progress/', views.ProgressView.as_view()),
    path('me/study-plan/', StudyPlanView.as_view()),
    path('me/study-plan/items/', ItemCreateView.as_view()),
    path('me/study-plan/availability/', AvailabilityView.as_view()),
    path('me/history/', HistoryView.as_view()),
    path('me/advice/', AdviceView.as_view()),
    path('me/predictions/', PredictionsView.as_view()),
    path('me/workload/', views.WorkloadView.as_view()),
]
