from django.urls import path

from . import lecturer_views as v

urlpatterns = [
    path('courses/', v.CoursesView.as_view()),
    path('students/', v.StudentsView.as_view()),
    path('history/', v.HistoryView.as_view()),
]
