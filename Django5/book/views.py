from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def book_detail_query_string(request):
    book_id = request.GET.get("id")
    name = request.GET.get("name")
    return HttpResponse(f"你要查找的图书ID为{book_id},图书名称为{name}")

def book_detail_path(request,book_id):
    return HttpResponse(f"你要查找的图书ID为{book_id}")

def book_str(request,book_id):
    return HttpResponse(f"你要查找的图书ID为{book_id}")

def book_slug(request,book_id):
    return HttpResponse(f"你要查找的图书ID为{book_id}")

def book_path(request,book_id):
    return HttpResponse(f"你要查找的图书ID为{book_id}")