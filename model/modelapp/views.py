from django.shortcuts import render

# Create your views here.
def GetAddUserpage(request):
    return render(request, 'adduser.html')