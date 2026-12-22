from django.urls import path

from . import admin_system_views as v

urlpatterns = [
    path('roles/', v.RolesView.as_view()),
    path('configuration/', v.ConfigurationView.as_view()),
    path('configuration/<str:key>/', v.ConfigurationDetailView.as_view()),
    path('audit/', v.AuditLogView.as_view()),
]
