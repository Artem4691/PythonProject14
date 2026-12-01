from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from .models import Book


def book_list(request: HttpRequest) -> HttpResponse:
    books = Book.objects.all()

    # Поиск по названию
    search: str | None = request.GET.get("search")
    if search:
        books = books.filter(title__icontains=search)

    # Фильтр по диапазону цен
    price_min: str | None = request.GET.get("price_min")
    price_max: str | None = request.GET.get("price_max")
    if price_min:
        books = books.filter(price__gte=price_min)
    if price_max:
        books = books.filter(price__lte=price_max)

    # Сортировка по цене или рейтингу
    sort: str | None = request.GET.get("sort")
    if sort == "price_asc":
        books = books.order_by("price")
    elif sort == "price_desc":
        books = books.order_by("-price")
    elif sort == "rating":
        books = books.order_by("-rating")

    return render(request, "books/list.html", {"books": books})


def book_detail(request: HttpRequest, id: int) -> HttpResponse:
    book = get_object_or_404(Book, id=id)
    return render(request, "books/detail.html", {"book": book})
