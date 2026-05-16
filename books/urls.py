from django.urls import path
from .views import *
urlpatterns = [
    path('', index, name='index'),
    path('addBook/', add_book, name='addBook'),
    path('addAuthor/', add_author, name='addAuthor'),
    path('book/', book_list, name='book_list'),
    path('book/<int:pk>/', book_detail, name='book_detail'),
    path('book/search/', search_book, name='search'),
    path('book/stats', books_stats, name='books_stats'),
    path('book/author', books_with_authors, name='books_with_authors'),
]