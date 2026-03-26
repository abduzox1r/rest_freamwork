from django.urls import path
from .views import (
    FilmsListAPIView,
    FilmsCreateApiView,
    FilmsDetailApiView,
    FilmsEditApiView,
    FilmsDeleteApiView
)

urlpatterns = [
    path('films/', FilmsListAPIView.as_view(), name='films-list'),
    path('films/create/', FilmsCreateApiView.as_view(), name='films-create'),
    path('films/<int:pk>/', FilmsDetailApiView.as_view(), name='films-detail'),
    path('films/<int:pk>/edit/', FilmsEditApiView.as_view(), name='films-edit'),
    path('films/<int:pk>/delete/', FilmsDeleteApiView.as_view(), name='films-delete'),
]