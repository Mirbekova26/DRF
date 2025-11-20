from django.shortcuts import render
from rest_framework import viewsets
from .models import Product,Category
from .serializers import ProductSerializer,CategorySerializer

class CategeryViewset(viewsets.ModelViewSet):
    queryset =  Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'

class ProductViewset(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'category__slug'
