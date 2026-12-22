from django.urls import path

from . import notification_views as v

urlpatterns = [
    path('', v.NotificationsView.as_view()),
    path('read-all/', v.ReadAllView.as_view()),
    path('<uuid:notification_id>/read/', v.ReadView.as_view()),
]
