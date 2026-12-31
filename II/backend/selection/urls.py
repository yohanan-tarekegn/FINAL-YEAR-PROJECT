from django.urls import path

from . import views

urlpatterns = [
    path('', views.OverviewView.as_view()),
    path('requests/', views.RequestsView.as_view()),
    path('requests/<uuid:pk>/', views.RequestView.as_view()),
    path('requests/<uuid:pk>/submit/', views.SubmitView.as_view()),
]
