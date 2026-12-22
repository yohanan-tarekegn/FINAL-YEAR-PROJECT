from django.urls import path

from . import advisor_views as v

urlpatterns = [
    path('dashboard/', v.DashboardView.as_view()),
    path('advisees/', v.AdviseesView.as_view()),
    path('advisees/<uuid:student_id>/progress/', v.ProgressView.as_view()),
    path('advisees/<uuid:student_id>/workload/', v.WorkloadView.as_view()),
    path('advisees/<uuid:student_id>/predictions/', v.PredictionsView.as_view()),
    path('sessions/', v.SessionsView.as_view()),
    path('sessions/<uuid:session_id>/', v.SessionDetailView.as_view()),
    path('recommendations/', v.RecommendationsView.as_view()),
]
