from django.shortcuts import render,HttpResponse
from django.http import HttpResponse
from .models import User,Article
def article_test(request):

    # user = User(username="皮卡丘",password="111111")
    # user.save()
    # articles = Article(title='现在已经出到精灵宝可梦第十代了',content='xxx',author=user)
    # articles.save()
    article = Article.objects.first()
    return HttpResponse(article.author.username)

def one_to_many(request):
    user = User.objects.first()
    articles = user.article_set.all()
    for article in articles:
        print(article.title)
    return HttpResponse('success!')
