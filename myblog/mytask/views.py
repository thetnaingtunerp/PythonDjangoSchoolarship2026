from django.shortcuts import render, HttpResponse

# Create your views here.
def about(request):
    return render(request, 'about.html')

def homepage(request):
    title = "My Blog Title"
    contex = {
        'abc':title,
        'name':'Mg Mg'
        }
    return render(request, 'home.html', contex)