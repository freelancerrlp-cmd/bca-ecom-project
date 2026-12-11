from django.shortcuts import render

# Create your views here.
def h_views(request):
    return render(request, 'index.html')