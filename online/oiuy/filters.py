from .models import Product
from django_filters import FilterSet


class ProductFilters(FilterSet):
    class Meta:
        model = Product
        fields = {
            'subcategory': ['exact'],
            'product_type': ['exact'],
            'print': ['gt', 'lt'],
        }