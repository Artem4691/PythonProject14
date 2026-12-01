from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название книги")
    author = models.CharField(max_length=150, verbose_name="Автор")
    price = models.FloatField(null=True, blank=True, verbose_name="Цена")
    rating = models.FloatField(default=5.0, verbose_name="Рейтинг")
    pages = models.IntegerField(verbose_name="Количество страниц")
    description = models.TextField(verbose_name="Описание")
    published_date = models.DateField(verbose_name="Дата публикации")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.title} ({self.author})"
