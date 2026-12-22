from django.urls import path

from . import student_views as sv

urlpatterns = [
    path('me/selection/', sv.SelectionView.as_view()),
    path('me/selection/preferences/', sv.PreferencesView.as_view()),
    path('me/selection/evaluate/', sv.EvaluateView.as_view()),
]
