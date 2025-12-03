# core/urls.py
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('timeline/', views.timeline_page_view, name='timeline'),
    
    # NOVAS URLS:
    # Ex: /timeline/edit/5/
    path('timeline/edit/<int:pk>/', views.timeline_edit_view, name='timeline_edit'),
    # Ex: /timeline/delete/5/
    path('timeline/delete/<int:pk>/', views.timeline_delete_view, name='timeline_delete'),
]