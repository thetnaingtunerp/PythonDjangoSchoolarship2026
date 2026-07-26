"""
URL configuration for myblog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.http import HttpResponse
from django.urls import path, include


from mytask import views

from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'posts', views.PostDataViewSet)


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)




urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about),
    path('', views.homepage, name='home'),
    path('creat/', views.createblog),
    path('save_blog/', views.save_blog),
    path('filterblog/', views.filter_blog, name='filterblog'),
    path('detail/<int:blogid>/', views.detail_blog, name='detail'),
    path('blog/', include('mytask.urls')),

    # Day 5 
    path('createblog/', views.createblog),
    path('api/', views.MyBlogView.as_view()),
    path('blogtemplate/', views.MyBlogTemplateView.as_view()),
    path('blogdetail/<int:pk>/', views.MyBlogDetailView.as_view(), name='blogdetail'),
    path('createblogview/', views.CreateBlogView.as_view(), name='createblogview'),
    path('createblogview2/', views.CreateBlogView.as_view(), name='createblogview'),
    
    # Day 6
    path('register/', views.register, name='register'),
    path('accounts/login/', views.login_view, name='login'),
    
    path("api-auth/", include("rest_framework.urls")),
    
    #day 8
    path('postdata/', views.postdata_list, name='postdata_list'),
    path('postdata/<int:pk>/', views.postdata_detail, name='postdata_detail'),
    
    path('postdata2/', views.PostDataListCreateView.as_view(), name='PostDataListCreateView'),
    
    path('api/', include(router.urls)), #api/posts/

    #Day 9
    path('mixin/', views.PostDataListCreateView2.as_view(), name='PostDataListCreateView2'),
    path('mixin/<int:pk>/', views.PostDataDetailView2.as_view(), name='PostDataDetailView2'),
    path('register_api/', views.RegisterView.as_view(), name='register'),
    path('login_api/', views.LoginView.as_view(), name='login_api'),
    path('logout_api/', views.LogoutView.as_view(), name='logout_api'),

    #Day 10
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('hello/', views.HelloView.as_view(), name='hello'),

]
