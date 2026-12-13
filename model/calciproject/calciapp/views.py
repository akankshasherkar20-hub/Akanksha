from django.shortcuts import render

# Create your views here.
def Additionpage(request):
    return render(request,"addition.html")

def addition(request):
    num1 = request. GET["num1"]
    num2 = request. GET["num2"]

    answer = int(num1) + int(num2)
    return render(request,"addition.html",{"num1":num1, "num2":num2, "answer":answer})
