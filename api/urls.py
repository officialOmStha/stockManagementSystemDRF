from django.urls import path
from . import views as v

urlpatterns = [
    path('', v.index, name='index'),
    path('api/category', v.manageCategory, name="category"),
    path('api/product', v.manageProduct, name="product"),
]
