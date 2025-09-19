from django.shortcuts import render ,redirect , get_object_or_404
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate , login ,logout 
from django.contrib.auth.decorators import login_required

from .models import custom

# Create your views here.

def SignUP(request):
    if request.method == 'GET':
        return render(request,"SingUp.html")

    if request.method == 'POST':
        try:
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            Number = request.POST.get('number')
            Password = request.POST.get('password')
            hash = make_password(Password)
            user = custom(First_name = first_name , Last_name = last_name,
                          number = Number , password = hash)
            user.save()
        except Exception as e:
            print("error",e)
    return render(request,"SingUp.html")


def SignIn(request):
    if request.method == 'GET':
        return render(request,"SignIn.html")
    if request.method == "POST":
        try:
            Number = request.POST.get('login_number')
            Password = request.POST.get('login_password')
            user = authenticate(request , number = Number , password = Password)
            if user:
                login(request , user)
                return redirect("/home")
        except:
            return render(request,"SignIn.html")
            
    return render(request,"SignIn.html")


def view(view_fun):
    def wrapper(request ,*args ,**kwargs):
        if not request.user.is_authenticated:
            return redirect("/login") 
        return view_fun(request ,*args,**kwargs)
    return wrapper



@login_required
def Home(request):
    data = custom.objects.all()
    return render(request,"Home.html",{'data':data})

def Logout(request):
    logout(request)
    return redirect("/login")



def Edit(request,Id):
    data = custom.objects.filter(id = Id).first()
    return render(request,"Update.html",{"Data":data})

def Update(request,Id):    
    if request.method=='POST':
        user = custom.objects.get(id = Id)
        user.First_name = request.POST["first_update"]
        user.Last_name = request.POST["last_update"]
        user.number = request.POST['number_update']
        user.save()
        return redirect("/home/")

def Delete(request, Id):
    print("Id****",Id)
    delet = get_object_or_404(custom, id=Id)
    delet.delete()
    return redirect('/home')




