from django.shortcuts import render
from datetime import datetime
# Create your views here.

class User:
    def __init__(self,name,age):
        self.name=name
        self.age=age
def home(request):
    context={'name':"PARINAY WANI",
    'age':23,
    'is_student':'True',
    'skills':['Python','Django','SQL'],
    'user':User('Parinay',23),
    'blog':{'title':'My First Blog Post',
    'author':{'name':'Parinay','age':23},
    'content':'<b>This is the content of my first blog post</b>',
    'created_at':datetime(2026,8,18,10,30)},
    'empty_value':None,}    

    return render(request,'blog/home.html',context)
    

