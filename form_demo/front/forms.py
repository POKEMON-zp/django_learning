from django import forms
from django.core import validators

from .models import Article


class MessageBoardForm(forms.Form):
    title = forms.CharField(min_length=2, max_length=20,label="标题",error_messages={
        'min_length':'标题最小长度不能少于2！',
        'max_length':'标题最大长度不能超过20！'
    })

    content = forms.CharField(widget=forms.Textarea,label='内容')
    email = forms.EmailField(label='邮箱')

class RegisterForm(forms.Form):
    telephone = forms.CharField(validators=[validators.RegexValidator(regex=r'^1[345678]\d{9}$',message='手机号码格式不符合')])
    pwd1 = forms.CharField(min_length=6,max_length=20)
    pwd2 = forms.CharField(min_length=6,max_length=20)

    def clean(self):
        cleaned_data = super().clean()
        pwd1 = cleaned_data.get("pwd1")
        pwd2 = cleaned_data.get("pwd2")
        if pwd1 != pwd2:
            raise forms.ValidationError('两次密码输入不一样')
        else:
            return cleaned_data

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = '__all__'