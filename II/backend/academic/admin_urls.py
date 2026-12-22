from django.urls import path

from .admin_views import InstructorsView, router

urlpatterns = [path('instructors/', InstructorsView.as_view())] + router.urls
