from django.urls import path

from selection import entry_points as ep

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
    path('entry-points/', ep.EntryPointsView.as_view()),
    path('entry-points/upload/', ep.EntryPointUploadView.as_view()),
    path('entry-points/<uuid:pk>/', ep.EntryPointView.as_view()),
    path('entry-points-template/', ep.EntryPointTemplateView.as_view()),
]
