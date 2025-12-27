from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('undo/', views.undo_last, name='undo'),
    path('history/', views.history, name='history'),
]