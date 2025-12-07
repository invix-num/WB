from django.urls import path, include

from .models import CartItem
from .views import (UserProfileViewSet, CategoryListAPIView,
                    SubCategoryListAPIView, ProductListAPIView, ProductDetailAPIView, SubCategoryDetailAPIView,
                    ProductImageViewSet, ReviowViewSet, CategoryDetailAPIView, RegisterView, LoginView, LogoutView,
                    CartViewSet, CartItemViewSet)
from rest_framework import routers
router = routers.DefaultRouter()
router.register('users', UserProfileViewSet)
router.register('images', ProductImageViewSet)
router.register('reviow', ReviowViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('sub_category/', SubCategoryListAPIView.as_view(), name='sud_category_list'),
    path('sub_category/<int:pk>/',SubCategoryDetailAPIView.as_view(), name='sud_category_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('cart/', CartViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_detail'),
    path('cart_item/<int:pk>', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}), name='cart_item'),
]

