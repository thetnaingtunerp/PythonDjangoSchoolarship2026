from django.http import JsonResponse
from django.shortcuts import render, HttpResponse, redirect
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, CreateView,DeleteView
from .models import *
from .tests import sumnumber

from .forms import *
from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

from .serializers import PostDataSerializer,RegisterSerializer
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets

from rest_framework.permissions import IsAuthenticated

# Create your views here.

@login_required
def about(request):
    ans=sumnumber(40,20)
    print(ans)
    return render(request, 'about.html')

@login_required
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

@login_required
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
class LoginRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')  # Redirect to the login page if not authenticated
        return super().dispatch(request, *args, **kwargs)

class MangaerRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_superuser:
            return redirect('login')  # Redirect to the login page if not authenticated or not a manager
        return super().dispatch(request, *args, **kwargs)

class MyBlogTemplateView(MangaerRequiredMixin,ListView): #GET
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


# Day 8 - Serializer
@api_view(["GET", 'POST'])
def postdata_list(request):
    if request.method == 'GET':
        postdata = PostData.objects.all()
        serializer = PostDataSerializer(postdata, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = PostDataSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def postdata_detail(request, pk):
    try:
        postdata = PostData.objects.get(pk=pk)
    except PostData.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PostDataSerializer(postdata)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = PostDataSerializer(postdata, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        postdata.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class PostDataListCreateView(APIView):
    def get(self, request):
        postdata = PostData.objects.all()
        serializer = PostDataSerializer(postdata, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PostDataSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PostDataDetailView(APIView):
    def get_object(self, pk):
        try:
            return PostData.objects.get(pk=pk)
        except PostData.DoesNotExist:
            return None

    def get(self, request, pk):
        postdata = self.get_object(pk)
        if postdata is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = PostDataSerializer(postdata)
        return Response(serializer.data)

    def put(self, request, pk):
        postdata = self.get_object(pk)
        if postdata is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = PostDataSerializer(postdata, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        postdata = self.get_object(pk)
        if postdata is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        postdata.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class PostDataViewSet(viewsets.ModelViewSet):
    queryset = PostData.objects.all()
    serializer_class = PostDataSerializer
    

# Day 9
from rest_framework import mixins
from rest_framework import generics
from rest_framework.permissions import AllowAny

class PostDataListCreateView2(mixins.ListModelMixin,
                              mixins.CreateModelMixin,
                            
                              generics.GenericAPIView):
    queryset = PostData.objects.all()
    serializer_class = PostDataSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class PostDataDetailView2(mixins.RetrieveModelMixin,
                          mixins.UpdateModelMixin,
                          mixins.DestroyModelMixin,
                          generics.GenericAPIView):
    queryset = PostData.objects.all()
    serializer_class = PostDataSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)



class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class LoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return Response({
                "message":"Login Success"
            })

        return Response({
            "message":"Invalid Credentials"
        }, status=400)

class LogoutView(APIView):

    def post(self, request):

        logout(request)

        return Response({
            "message":"Logout Success"
        })

# Day 10

class HelloView(APIView):
    permission_classes = (IsAuthenticated, )

    def get(self, request):
        content = {'message': 'Hello, PythonDjangoSchoolarship2026'}
        return Response(content)