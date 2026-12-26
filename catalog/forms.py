from django import forms

from catalog.models import Product

BANNED_WORDS = [
    "казино",
    "криптовалюта",
    "крипта",
    "биржа",
    "дешево",
    "бесплатно",
    "обман",
    "полиция",
    "радар",
]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "image",
            "category",
            "price",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update(
                {
                    "class": "form-control",
                }
            )

        self.fields["description"].widget.attrs.update(
            {
                "rows": 4,
            }
        )

        self.fields["image"].widget.attrs.update(
            {
                "class": "form-control",
            }
        )

        self.fields["category"].widget.attrs.update(
            {
                "class": "form-select",
            }
        )

    def clean_name(self):
        name = self.cleaned_data.get("name", "")

        for word in BANNED_WORDS:
            if word.casefold() in name.casefold():
                raise forms.ValidationError(
                    f"Название содержит запрещённое слово: {word}"
                )

        return name

    def clean_description(self):
        description = self.cleaned_data.get("description", "")

        for word in BANNED_WORDS:
            if word.casefold() in description.casefold():
                raise forms.ValidationError(
                    f"Описание содержит запрещённое слово: {word}"
                )

        return description

    def clean_price(self):
        price = self.cleaned_data.get("price")

        if price is not None and price < 0:
            raise forms.ValidationError("Цена продукта не может быть отрицательной.")

        return price
