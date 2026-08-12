from django.urls import path

from .views import AssignmentViewSet

urlpatterns = [
    #GET /api/assignment/
    #POST/api/assignment/
    path("",AssignmentViewSet.as_view({"get": "list", "post": "create"})),
]

