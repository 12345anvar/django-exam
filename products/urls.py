from django.urls import path

from products.views import product_detail_view, products_list_view, products_view

app_name = 'products'

urlpatterns = [
    path('', products_view, name='products'),
    path('list/', products_list_view, name='products-list'),
    path('<int:product_id>/', product_detail_view, name='product-detail'),
]
