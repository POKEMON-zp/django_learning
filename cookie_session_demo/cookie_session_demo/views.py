from django.shortcuts import HttpResponse

def add_cookie(request):
    response = HttpResponse('设置cookie')
    max_age = 60*60*24*7
    response.set_cookie('username', 'zhilaio', max_age=max_age)
    return response

def add_session(request):
    request.session['user_id']='zhiliao'
    return HttpResponse('add session')