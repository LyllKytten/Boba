from django.urls import path

from .views import *

urlpatterns = [
    path('', book_list, name='book_list'),
    path('book/new/', book_create, name='book_create'),
    path('book/<int:pk>/edit/', book_update, name='book_update'),
    path('book/<int:pk>/delete/', book_delete, name='book_delete'),
]