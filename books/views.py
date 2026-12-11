from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404

from .forms import BookForm
from .models import Book, Category


def book_list(request: HttpRequest) -> HttpResponse:
    books = Book.objects.all()


    search: str | None = request.GET.get("search")
    if search:
        books = books.filter(title__icontains=search)


    price_min: str | None = request.GET.get("price_min")
    price_max: str | None = request.GET.get("price_max")
    if price_min:
        books = books.filter(price__gte=price_min)
    if price_max:
        books = books.filter(price__lte=price_max)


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

def book_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm()

    return render(request, "books/create.html", {"form": form})


    if request.method == "POST":
        title = request.POST.get("title")
        author = request.POST.get("author")
        price = request.POST.get("price") or None
        rating = request.POST.get("rating") or 5.0
        pages = request.POST.get("pages")
        description = request.POST.get("description")
        published_date = request.POST.get("published_date")
        category_id = request.POST.get("category") or None

        Book.objects.create(
            title=title,
            author=author,
            price=price,
            rating=rating,
            pages=pages,
            description=description,
            published_date=published_date,
            category_id=category_id,
        )
        return redirect("book_list")

    return render(request, "books/create.html", {"categories": categories})