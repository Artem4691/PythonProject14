"""
URL configuration for shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from category.views import product_create
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from books.views import book_create, book_detail, book_list
from category.views import category_list, product_detail, product_list

urlpatterns = [
    path("admin/", admin.site.urls),
    # Старый сайт (игры)
    path("", product_list, name="product_list"),
    path("product/<int:id>/", product_detail, name="product_detail"),
    path("categories/", category_list, name="category_list"),
    path("product/create", product_create, name="product_create"),
    # Новый каталог (книги)
    path("books/", book_list, name="book_list"),
    path("books/create/", book_create, name="book_create"),
    path("books/<int:id>/", book_detail, name="book_detail")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)