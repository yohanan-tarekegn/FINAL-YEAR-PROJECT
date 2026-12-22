from django.urls import path

from .admin_views import ChoicesView, router

urlpatterns = [path('choices/', ChoicesView.as_view())] + router.urls
