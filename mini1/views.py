from django.shortcuts import render

from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Product
from .serializers import ProductSerializer


def home(request):
    return render(request, 'home.html')


class ProductViewSet(ReadOnlyModelViewSet):
    """
    Read-only API
    Supports:
    ?category=1
    ?price__gte=100
    ?price__lte=1000
    ?search=laptop
    """

    queryset = Product.objects.select_related(
        'category'
    ).all()

    serializer_class = ProductSerializer

    filterset_fields = {
        'category': ['exact'],
        'price': ['gte', 'lte'],
    }

    search_fields = [
        'name',
        'description'
    ]