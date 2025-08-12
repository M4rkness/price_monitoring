from django.urls import path
from . import views

urlpatterns = [
    path('check-price/<int:product_id>/', views.check_price_view, name='check_price'),
    
    path('add-product/', views.add_product, name="add_product"),
    path('product-list', views.product_list, name="product_list")
]
