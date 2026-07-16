from django.urls import path
from .views import ProductViewSet, ProductModelViewSet

urlpatterns = [
    path('', ProductViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('',ProductModelViewSet.as_view({'get': 'list', 'post': 'create'}))
]