from django.urls import path

from . import registrar_views as v

urlpatterns = [
    path('periods/', v.PeriodsView.as_view()),
    path('periods/<uuid:pk>/', v.PeriodView.as_view()),
    path('periods/<uuid:pk>/publish/', v.PublishView.as_view()),
    path('periods/<uuid:pk>/close/', v.CloseView.as_view()),
    path('periods/<uuid:pk>/events/', v.EventsView.as_view()),
    path('periods/<uuid:pk>/upload/', v.UploadView.as_view()),
    path('events/<uuid:pk>/', v.EventView.as_view()),
    path('schedule-template/', v.TemplateView.as_view()),
]
