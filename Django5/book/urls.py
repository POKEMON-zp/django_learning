from django.urls import path
from . import views
app_name = 'book'
urlpatterns = [
    #http://127.0.0.1:8000/book?id=100&name=精灵宝可梦
    path('' , views.book_detail_query_string),
    #http://127.0.0.1:8000/book/1
    path('<int:book_id>',views.book_detail_path),
    path('str/<str:book_id>',views.book_str),
    path('slug/<slug:book_id>',views.book_slug,name='book_slug'),
    path('path/<path:book_id>',views.book_path,name='book_path'),
]