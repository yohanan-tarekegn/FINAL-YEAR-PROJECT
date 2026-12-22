from django.urls import path

from . import views as v

urlpatterns = [
    path('dashboard/', v.DashboardView.as_view()),
    path('courses/', v.CoursesView.as_view()),
    path('courses/<uuid:offering_id>/', v.CourseDetailView.as_view()),
    path('courses/<uuid:offering_id>/assessments/', v.AssessmentCreateView.as_view()),
    path('assessments/<uuid:assessment_id>/', v.AssessmentDetailView.as_view()),
    path('assessments/<uuid:assessment_id>/scores/', v.ScoresView.as_view()),
    path('results/', v.ResultsView.as_view()),
]
