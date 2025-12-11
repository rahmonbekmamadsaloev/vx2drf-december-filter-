from django.urls import path
from .views import books_list_create, book_detail

urlpatterns = [
    path('books/', books_list_create),
    path('books/<int:pk>/', book_detail),
]
