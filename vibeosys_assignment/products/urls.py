from django.urls import path
from .views import ProductListView, ProductInfoView, ProductAddView, ProductUpdateView

urlpatterns = [
    path("product/list", ProductListView.as_view(), name="product-list"),
    path("product/<int:pid>/info", ProductInfoView.as_view(), name="product-info"),
    path("product/add", ProductAddView.as_view(), name="product-add"),
    path("product/<int:pid>/update", ProductUpdateView.as_view(), name="product-update"),
]
