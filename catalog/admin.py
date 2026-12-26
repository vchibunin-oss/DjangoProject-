from django.contrib import admin

from .forms import ProductForm
from .models import Category, Product

admin.site.register(Category)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductForm
