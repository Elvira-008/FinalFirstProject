from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter
from .views import *


router = SimpleRouter()
router.register(r'user', UserProfileViewSet, basename='user')
router.register(r'product_image', ProductImageViewSet, basename='product_image')
router.register(r'comment', CommentViewSet, basename='comment')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart_item', CartItemViewSet, basename='cart_item')


urlpatterns = [
    path('', include(router.urls)),
    path('categories/', CategoryListAPIView.as_view(), name='category_list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategories/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategories/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('products/', ProductListAPIView.as_view(), name='product_list')
]