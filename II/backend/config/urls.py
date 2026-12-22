from django.urls import include, path

urlpatterns = [
    path('api/v1/admin/structure/', include('academic.admin_urls')),
    path('api/v1/admin/', include('accounts.admin_system_urls')),
    path('api/v1/students/', include('students.urls')),
    path('api/v1/study-plan-items/', include('planning.urls')),
    path('api/v1/admin/accounts/', include('accounts.admin_urls')),
    path('api/v1/auth/', include('accounts.urls')),
]
