from django.urls import path

from .staff_views import StudentChoicesView, router

urlpatterns = [path('student-choices/', StudentChoicesView.as_view())] + router.urls
