from django.urls import path
from .views import FormListCreateView, FormDetailView
from django.shortcuts import render

urlpatterns = [
    path('forms-page/', lambda request: render(request, 'forms/forms.html')),
    path('', FormListCreateView.as_view(), name='form-list-create'),
    path('<int:pk>/', FormDetailView.as_view(), name='form-detail'),
]