from django.urls import include, path

urlpatterns = [
    path('api/v1/notifications/', include('accounts.notification_urls')),
    path('api/v1/students/', include('students.urls')),
    path('api/v1/study-plan-items/', include('planning.urls')),
    path('api/v1/auth/', include('accounts.urls')),
]
