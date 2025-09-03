from django.urls import path
from . import views

urlpatterns = [
    path('', views.query_view, name='query'),         # Form page to submit symptoms
    path('history/', views.history_view, name='history'),  # Page to show past queries
]
