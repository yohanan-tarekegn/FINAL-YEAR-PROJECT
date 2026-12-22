from django.urls import path

from . import views as v

department_urlpatterns = [
    path('dashboard/', v.DashboardView.as_view()),
    path('programmes/', v.ProgrammesView.as_view()),
    path('filters/', v.FiltersView.as_view()),
    path('reports/<str:kind>/', v.DepartmentReportView.as_view()),
]
placement_urlpatterns = [path('<str:kind>/', v.PlacementReportView.as_view())]
