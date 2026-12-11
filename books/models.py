from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название жанра")

    def __str__(self) -> str:
        return self.name


class Book(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Жанр",
    )
    title = models.CharField(max_length=255, verbose_name="Название книги")
    author = models.CharField(max_length=150, verbose_name="Автор")
    price = models.FloatField(null=True, blank=True, verbose_name="Цена")
    rating = models.FloatField(default=5.0, verbose_name="Рейтинг")
    pages = models.IntegerField(verbose_name="Количество страниц")
    description = models.TextField(verbose_name="Описание")
    published_date = models.DateField(verbose_name="Дата публикации")
    image = models.ImageField(upload_to="books/", null=True, blank=True, verbose_name="Обложка")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.title} ({self.author})"
