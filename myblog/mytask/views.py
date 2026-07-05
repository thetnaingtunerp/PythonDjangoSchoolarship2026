from django.shortcuts import render, HttpResponse, redirect
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, CreateView,DeleteView
from .models import *
from .tests import sumnumber

from .forms import *
from django.contrib.auth import authenticate, login, logout


# Create your views here.
def about(request):
    ans=sumnumber(40,20)
    print(ans)
    return render(request, 'about.html')

def homepage(request):
    title = "My Blog Title"
    cat_data = Category.objects.all()
    blogs = MyBlog.objects.all()
    contex = {
        'abc':title,
        'name':'Mg Mg',
        'datas':cat_data,
        'blogs':blogs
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
    # Category.objects.create(category_name=cate) 
    cat=Category(category_name=cate)  
    cat.save()
    return redirect("url:home")

def filter_blog(request):
    cid = request.GET.get('cid')
    cat_obj = Category.objects.get(id=cid)  #Drink
    filter_data = MyBlog.objects.filter(category=cat_obj)
    context = {
        'blogs': filter_data
    }
    return render(request, 'home.html', context)
    
def detail_blog(request, blogid):
    blog = MyBlog.objects.get(id = blogid)
    if request.method == 'POST':
        title = request.POST.get('title')
        pbody = request.POST.get('post_body')
        blogs = MyBlog.objects.filter(id = blogid)
        blogs.update(title=title, post_body=pbody)
        return redirect('/')
     
    context = {
        'blog':blog
    }
    
    return render(request, 'blogdetail.html', context)
    
    
# day 5
def createblog(request):
    form = MyblogModelForm()
    if request.method == 'POST':
        fm = MyblogModelForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect('/')
    context = {"fm": form}
    return render(request, 'createblog.html', context)


# CRUD get, post , delete, put, patch
#Api : 13.34.456.55/api/ [GET, POST, PUT, PATCH, DELETE]

class MyBlogView(View):
    def get(self, request):
        blogs = MyBlog.objects.all()
        context = {
            'blogs': blogs
        }
        return render(request, 'home.html', context)
    def post(self, request):
        fm = MyblogModelForm(request.POST)
        if fm.is_valid():
            fm.save()        
        return redirect('/')  
    
    def put(self, request):
        return HttpResponse("This is put method")
    
    def delete(self, request):
        return HttpResponse("This is delete method")
    
# class MyBlogTemplateView(TemplateView):
#     template_name = 'home.html'
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         blogs = MyBlog.objects.all()
#         category = Category.objects.all()
#         context['datas'] = category
#         context['blogs'] = blogs
#         return context

class MyBlogTemplateView(ListView): #GET
    template_name = 'home.html'
    model = MyBlog
    context_object_name = 'blogs'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = Category.objects.all()
        context['datas'] = category
        return context

class MyBlogDetailView(DetailView): #GET
    template_name = 'blogdetail.html'
    model = MyBlog
    context_object_name = 'blog'
    def context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        return context

class CreateBlogView(CreateView): #POST
    template_name = 'createblog.html'
    model = MyBlog
    form_class = MyblogModelForm
    success_url = '/'
    def form_valid(self, form):
        phone = form.cleaned_data['title']
        if len(phone) < 5:
            form.add_error('title', 'Title must be at least 5 characters long')
            return self.form_invalid(form)
        elif len(phone) > 20:
            form.add_error('title', 'Title must be less than 20 characters long')
            return self.form_invalid(form)
        return super().form_valid(form)
    
class UpdateBlogView(CreateView): #PUT
    template_name = 'createblog.html'
    model = MyBlog
    form_class = MyblogModelForm
    success_url = '/'
    def form_valid(self, form):
        phone = form.cleaned_data['title']
        if len(phone) < 5:
            form.add_error('title', 'Title must be at least 5 characters long')
            return self.form_invalid(form)
        elif len(phone) > 20:
            form.add_error('title', 'Title must be less than 20 characters long')
            return self.form_invalid(form)
        return super().form_valid(form)

class DeleteBlogView(DeleteView): #DELETE
    template_name = 'deleteblog.html'
    model = MyBlog
    success_url = '/'

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        fm = RegisterForm(request.POST)
        if fm.is_valid():
            fm.save()
            
            return redirect('/')
        else:
            print(fm.errors)
            return render(request, 'register.html', {'form': fm})
    context = {"form": form}
    return render(request, 'register.html', context)

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
        else:
            return redirect('/register')
        

    return render(request, 'login.html')


