from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            "title",
            "author",
            "category",
            "price",
            "rating",
            "pages",
            "published_date",
            "description",
            "image",
        ]
        widgets = {
            "published_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["style"] = (
                "width: 100%; padding: 8px; border: 1px solid #cbd5e1; "
                "border-radius: 6px; box-sizing: border-box;"
            )

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price < 0:
            raise forms.ValidationError("Цена не может быть отрицательной!")
        return price

    def clean_title(self):
        title = self.cleaned_data.get("title", "")
        if len(title.strip()) < 2:
            raise forms.ValidationError("Название книги должно содержать минимум 2 символа.")
        return title
