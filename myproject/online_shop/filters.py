from django_filters import FilterSet
from .models import UserProfile, Category, SubCategory, Product, Comment, Cart, CartItem


class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'sub_category': ['exact'],
            'price': ['gt', 'lt']
        }