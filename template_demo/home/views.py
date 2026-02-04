from django.http import HttpResponse
from django.shortcuts import render
from datetime import datetime

def index(request):
    return render(request,'index.html')
def baidu(request):
    return render(request,'baidu.html')

def info(request):
    class person:
        def __init__(self,username):
            self.username = username
    context = {
        "username":'精灵宝可梦',
        "book":{'图书名称':"神奇宝贝",'主角':'小智'},
        "books":[
            {'name': "神奇宝贝", '主角': '小智'},
            {'name': "口袋妖怪", '主角': '小智'}
        ],
        "person":person("小智")
    }
    return render(request,'info.html',context=context)

def if_view(request):
    grade = 34
    return render(request,'if.html',context={'grade':grade})

def for_view(request):

    person = {
        'username':"小智",
        "age":10,
        "dream":"宝可梦大师"
    }
    context = {
        "books": [
            {'name': "神奇宝贝", '主角': '小智'},
            {'name': "口袋妖怪", '主角': '小智'}
        ],
        "person":person
    }
    return render(request,'for.html',context=context)

def with_view(request):
    context = {
        "books":[
            {'name': "神奇宝贝", '主角': '小智'},
            {'name': "口袋妖怪", '主角': '小智'}
        ]
    }
    return render(request,'with.html',context = context)

def url_view(request):
    return render(request,'url.html')

def book_detail(request,book_id):
    return HttpResponse(f"你要查找的图书ID为{book_id}")

def filter_view(request):
    greet = "Hello xiaozhi , Welcome to pokemon world"
    context = {
        'greet':greet,
        'birthday':datetime.now(),
    }
    return render(request,'filter.html',context=context)

def templete_form(request):
    context = {
        'articles':['朱紫','阿尔宙斯','剑盾','传说']
    }
    return render(request,'xfz_index.html',context=context)

def static_view(request):
    return render(request,'static.html')