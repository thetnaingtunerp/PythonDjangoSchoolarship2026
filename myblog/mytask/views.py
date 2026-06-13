from django.shortcuts import render, HttpResponse, redirect
from .models import *


# Create your views here.
def about(request):
    return render(request, 'about.html')

def homepage(request):
    title = "My Blog Title"
    cat_data = Category.objects.all()
    contex = {
        'abc':title,
        'name':'Mg Mg',
        'datas':cat_data
        }
    return render(request, 'home.html', contex)


def createblog(request):
    if request.method == 'POST':
        cate =request.POST.get('category')
        Category.objects.create(category_name=cate)   
        return redirect('/')
    return render(request, 'createblog.html')


def save_blog(request):
    # save data to category
    cate =request.POST.get('category')
    Category.objects.create(category_name=cate)   
    return redirect('/')


