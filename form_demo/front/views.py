from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .forms import MessageBoardForm, RegisterForm, ArticleForm


@require_http_methods(['GET','POST'])
def index(request):
    if request.method == 'GET':
        form = MessageBoardForm()
        return render(request,'index.html',context = {'form':form})
    else:
        form = MessageBoardForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            content = form.cleaned_data['content']
            email = form.cleaned_data['email']
            return HttpResponse(f'{title},{content},{email}')
        else:
            print(form.errors)
            return HttpResponse('表单验证失败！')

@require_http_methods(['GET','POST'])
def register(request):
    if request.method == 'GET':
        return render(request,'register.html')
    else:
        form = RegisterForm(request.POST)
        if form.is_valid():
            telephone = form.cleaned_data.get('telephone')
            return HttpResponse(f'{telephone}')
        else:
            print(form.errors.get_json_data())
            return HttpResponse('表单验证失败！')

@require_http_methods(['GET','POST'])
def article_view(request):
    if request.method == 'GET':
        return render(request,'article.html')
    else:
        form = ArticleForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data.get('title')
            content = form.cleaned_data.get('content')
            return HttpResponse(f'{title},{content}')
        else:
            print(form.errors)
            return HttpResponse('表单验证失败！')