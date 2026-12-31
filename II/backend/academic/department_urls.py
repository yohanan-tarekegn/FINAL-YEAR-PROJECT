from django.urls import path

from . import department_views as v

urlpatterns = [
    path('programmes/', v.ProgrammesView.as_view()),
    path('curricula/', v.CurriculaView.as_view()),
    path('curricula/<uuid:pk>/', v.CurriculumView.as_view()),
    path('curricula/<uuid:pk>/courses/', v.CurriculumRowsView.as_view()),
    path('curricula/<uuid:pk>/courses/<uuid:course_id>/', v.CurriculumRowView.as_view()),
    path('curricula/<uuid:pk>/publish/', v.CurriculumPublishView.as_view()),
    path('curricula/<uuid:pk>/retire/', v.CurriculumRetireView.as_view()),
    path('curricula/<uuid:pk>/upload/', v.CurriculumUploadView.as_view()),
    path('curriculum-template/', v.CurriculumTemplateView.as_view()),
    path('courses/', v.CoursesView.as_view()),
    path('courses/<uuid:pk>/', v.CourseView.as_view()),
    path('courses/<uuid:pk>/prerequisites/', v.PrerequisitesView.as_view()),
    path('offerings/', v.OfferingsView.as_view()),
    path('offerings/<uuid:pk>/', v.OfferingView.as_view()),
    path('offerings/<uuid:pk>/assignments/', v.AssignmentsView.as_view()),
    path('offerings/<uuid:pk>/assignments/<uuid:staff_id>/', v.AssignmentView.as_view()),
]
