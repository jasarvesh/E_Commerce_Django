from django.urls import path
from . import views

urlpatterns = [
    path('add-questions/',views.questions_view, name="questions")
    ]