from django.urls import include, path

from academic.import_views import ImportView

urlpatterns = [
    path('api/v1/admin/imports/', ImportView.as_view()),
    path('api/v1/admin/structure/advisor-assignments/', include('advising.admin_urls')),
    path('api/v1/advisor/', include('advising.urls')),
    path('api/v1/admin/structure/', include('academic.admin_urls')),
    path('api/v1/admin/', include('accounts.admin_system_urls')),
    path('api/v1/notifications/', include('accounts.notification_urls')),
    path('api/v1/placement/', include('placement.staff_urls')),
    path('api/v1/students/', include('placement.urls')),
    path('api/v1/lecturer/', include('lecturer.urls')),
    path('api/v1/students/', include('students.urls')),
    path('api/v1/study-plan-items/', include('planning.urls')),
    path('api/v1/admin/accounts/', include('accounts.admin_urls')),
    path('api/v1/auth/', include('accounts.urls')),
]
