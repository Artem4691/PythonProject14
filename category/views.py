from django.http import HttpResponse
from django.http.request import HttpRequest
from django.shortcuts import render

from category.models import Product


def product_list(request: HttpRequest):
    products = Product.objects.filter()

    price_order = request.GET.get("price_order")

    if price_order:
        if price_order == "gte":
            products = products.order_by("price")
        else:
            products = products.order_by("-price")
    price_min = request.GET.get("price_min")
    price_max = request.GET.get("price_max")
    if price_min:
        products = products.filter(price__gte=price_min)

    if price_max:
        products = products.filter(price__lte=price_max)

    search = request.GET.get("search")

    if search:
        products = products.filter(name__icontains=search)

    return render(request, "list.html", {"products": products})


def product_detail(request: HttpRequest, id):
    product = Product.objects.get(id=id)

    return render(request, "detail.html", {"product": product})

def products(request):
    return HttpResponse("""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Товары</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background-color: #f4f6f9;
            padding: 40px 20px;
            color: #333;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: #fff;
            padding: 35px 40px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
        }
        h1 { color: #1e293b; border-bottom: 2px solid #e2e8f0; padding-bottom: 12px; }
        .btn {
            display: inline-block;
            margin-top: 15px;
            padding: 10px 20px;
            background-color: #2563eb;
            color: #fff;
            text-decoration: none;
            border-radius: 6px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Список товаров</h1>
        <p>Здесь скоро появятся товары из базы данных Django!</p>
        <a href="/button/" class="btn">← Вернуться в каталог</a>
    </div>
</body>
</html>""")
