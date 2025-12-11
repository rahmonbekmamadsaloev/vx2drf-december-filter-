from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.paginator import Paginator
from .models import Book
from .serializer import BookSerializer
from rest_framework import status
from .paganation import Paginations

@api_view(['GET','POST'])
def books_list_create(request):

    if request.method == 'GET':
        books = Book.objects.all()

        author = request.GET.get('author')
        genre = request.GET.get('genre')
        search = request.GET.get('search')

        if author:
            books = books.filter(author__icontains=author)

        if genre:
            books = books.filter(genre__icontains=genre)

        if search:
            books = books.filter(title__icontains=search)

        paginator = Paginations()
        result_page = paginator.paginate_queryset(books, request)
        serializer = BookSerializer(result_page, many=True)

        return paginator.get_paginated_response(serializer.data)

    if request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
@api_view(['GET', 'PUT', 'DELETE'])
def book_detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error": "Книга не найдена"}, status=404)

    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    if request.method == 'DELETE':
        book.delete()
        return Response({"message": "Книга удалена"})
