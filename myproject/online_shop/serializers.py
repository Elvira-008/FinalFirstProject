from rest_framework import serializers
from .models import UserProfile, Category, SubCategory, Product,ProductImage, Comment, Cart, CartItem


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'id', 'product_name', 'price', 'sub_category'


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
      model = SubCategory
      fields = ['id', 'sub_category_name']


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)

    class Meta:
      model = SubCategory
      fields = ['sub_category_name', 'products']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_image', 'category_name']


class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_categoryies = SubCategoryListSerializer(read_only=True, many=True)

    class Meta:
        model = Category
        fields = ['category_name', 'sub_categoryies']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = "__all__"


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "__all__"


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = "__all__"


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = "__all__"



