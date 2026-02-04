from django.db import models

class book(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=20)
    pub_time = models.DateTimeField(auto_now_add=True)
    price = models.FloatField(default=0)
    class Meta:
        db_table = 'book_table'
        ordering = ['-pub_time','name']

class Author(models.Model):
    is_active = models.BooleanField(default=True)
    username = models.CharField(max_length=100)
    date_joined = models.DateTimeField(auto_now=True)
    email = models.EmailField(max_length=100)
    visit_count = models.IntegerField(default=0)
    profile = models.TextField()
    website = models.URLField(max_length=100)