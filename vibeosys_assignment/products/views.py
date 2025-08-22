from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer


# GET /product/list?page=N
class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all().order_by("product_id")
    serializer_class = ProductSerializer


# GET /product/{pid}/info
class ProductInfoView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "product_id"
    lookup_url_kwarg = "pid"


# POST /product/add
class ProductAddView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


# PUT /product/{pid}/update
class ProductUpdateView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "product_id"
    lookup_url_kwarg = "pid"
