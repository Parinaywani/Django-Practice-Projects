from django.shortcuts import render
from django.db.models import Q
from .models import Post
# Create your views here.

def post_list(request):
    query=request.GET.get('q') # search keywords
    category=request.GET.get('category')# category filter

    # Search using Q objects   
    posts=Post.objects.all().order_by('-id')
    if query:
        posts=posts.filter(Q(title__icontains=query)|Q(content__icontains=query))

    # Category Filter    
    if category:
        posts=posts.filter(category__iexact=category)
    return render(request,'blog/post_list.html', {'posts' : posts,'query':query,'category':category})
