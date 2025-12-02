from django.shortcuts import render
from .models import Book


def book_list(request):
    """本の一覧表示ビュー"""
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})
