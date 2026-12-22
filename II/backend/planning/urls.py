from django.urls import path

from . import views

urlpatterns = [path('<uuid:item_id>/', views.StudyPlanItemView.as_view())]
