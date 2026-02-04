from django.shortcuts import render,HttpResponse
from django.db import connection
from .models import book
from datetime import datetime
def index(request):
    cursor = connection.cursor()
    # 拿到游标对象后执行sql语句
    cursor.execute("select * from book")
    # 获取所有的数据
    rows = cursor.fetchall()
    # 遍历查询到的数据
    for row in rows:
        print(row)
    return HttpResponse('查找成功')

def book_add(request):
    # Book = book(name='钻石与珍珠',author='小智',price=100)
    # Book.save()
    Book = book(name='剑盾',author='极巨化',price=99)
    Book.save()
    return HttpResponse('图书插入成功')

def book_query(request):
    #books = book.objects.all()
    books = book.objects.filter(name = '钻石与珍珠')
    for Book in books:
        print(Book.id ,Book.name, Book.author, Book.pub_time ,Book.price)
    return HttpResponse('查询成功')

def book_order(request):
    books = book.objects.order_by('-pub_time')
    for Book in books:
        print(Book.name)
    return HttpResponse('排序成功')

def book_update(request):
    Book = book.objects.get(id=3)
    Book.name = '朱紫'
    Book.author = '钛晶化'
    Book.pub_time = datetime.now()
    Book.save()
    return HttpResponse('更新成功')

def book_delete(request):
    Book = book.objects.get(name = 'go')
    Book.delete()
    return HttpResponse('删除成功')