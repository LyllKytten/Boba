import datetime

from django.http import HttpResponse
from django.shortcuts import render
from books.models import *

from djSQL.forms import AddBookForm, AddAuthorForm

from django.shortcuts import get_object_or_404
from django.db.models import Q, Count


# Create your views here.

def index(request):
    return HttpResponse("Hello, world. You're at the polls page.")

def add_author(request):
    form = AddAuthorForm()

    if request.method == "POST":
        form = AddAuthorForm(request.POST)

        if form.is_valid():
            author_name = form.cleaned_data['author_name']
            age = form.cleaned_data['age']
            isDead = form.cleaned_data['isDead']
            bio = form.cleaned_data['bio']

            new_entry = Author(name=author_name, age=age, isDead=isDead, bio=bio)
            new_entry.save()

            return HttpResponse("Author added")

    return render(request, "authorAdd.html", {'form': form})

def add_book(request):
    form = AddBookForm()
    if request.method == "POST":
        form = AddBookForm(request.POST)
        if form.is_valid():

            name = form.cleaned_data['name']
            author = form.cleaned_data['author_name']
            url = form.cleaned_data['url']
            file = form.cleaned_data['file']
            date = datetime.datetime.now()

            new_entry = Book(name=name, author=Author.objects.get(name=author), url=url, publication_date=date)
            new_entry.save()
            new_entry2 = BookDetail(book=new_entry, file=file)
            new_entry2.save()

            return HttpResponse("Book added")

    return render(request, "bookAdd.html", {"form": form})

def book_list(request):
    books = Book.objects.all()
    return render(request, "books/book_list.html", {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "books/book_detail.html", {'book': book})

def search_book(request):
    query = request.GET.get('q', "")
    query = query.strip().lower()

    if query:
        words = query.split()
        filters = Q()
        for word in words:
            filters |= Q(name__icontains=word)

        books = Book.objects.filter(filters)

    else:
        books = []

    return render(request, "books/search.html", {'books': books})

def books_stats(request):
    books_per_author = Book.objects.values("author__name").annotate(counter=Count("id")).order_by("author")
    return render(request, "books/books_stats.html", {'books_per_author': books_per_author})

def books_with_authors(request):
    books = Book.objects.select_related("author")
    return render(request, 'books/books_with_authors.html', {"books": books})