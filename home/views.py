from django.shortcuts import render
# A decorator in Python is a special function that modifies 
# the behavior of another function — usually by adding some logic before or after it runs.
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate , login , logout
from .models import Receipt
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User

@login_required(login_url = '/login/')
def receipts(request):
    if request.method =='POST':
        data = request.POST
        name = data.get('name')
        price = data.get('price')
        quantity = data.get('quantity')
        total = float(price) * int(quantity)
        Receipt.objects.create(
            name = name ,
            price = price ,
            quantity = quantity,
            total = total 
        )
        return redirect('recepts')
    query_set = Receipt.objects.all()
    if request.GET.get('search'):
        query_set = query_set.filter(
            name__icontains=request.GET.get('search'))
    total_sum = sum(receipt.total for receipt in query_set)
    context = {'receipts': query_set, 'total_sum': total_sum}
    return render(request , 'recepts.html',context)

@login_required(login_url = '/login/')
def update_receipt(request, id):
    query_set = Receipt.objects.get(id = id)
    if request.method == 'POST':
        data = request.POST
        name = data.get('name')
        price = data.get('price')
        quantity = data.get('quantity')
        total = float(price) * int(quantity)

        query_set.name = name 
        query_set.price = price
        query_set.quantity = quantity
        query_set.total = total
        query_set.save()
        return redirect('/')
    context = {'receipts': query_set}
    return render(request, 'update_recepts.html', context)

@login_required(login_url = '/login/')
def delete_receipt(request , id):
    query_set = Receipt.objects.get(id = id)
    query_set.delete()
    return redirect('/')

def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_auth = authenticate(username = username , password = password)
        if user_auth:
            login(request,user_auth)
            messages.success(request,"User successfully login")
            return redirect('recepts')
        messages.error(request,"USER NOT FOUND!!! ")
    return render(request,'login.html')

@login_required(login_url='/login/')
def custom_logout(request):
    logout(request)
    return redirect('login')

def register_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        dob = request.POST.get('dob')
        age = request.POST.get('age')
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_obj = User.objects.filter(username =username,password= password)
        if user_obj.exists():
            messages.error(request , "User already exists, Try another username")
            return redirect('register')
        user_obj = User.objects.create_user(username = username,password= password)
        #user_obj.set_password(password)
        user_obj.save()
        messages.success(request,"You have been successfully registered")
        return redirect('login')
    return render(request, 'register.html')

@login_required(login_url='/login/')
def pdf(request):
    if request.method == 'POST':
        data = request.POST    
        name = data.get('name')
        price = data.get('price')
        quantity = data.get('quantity')
        total = float(price) * int(quantity)

        Receipt.objects.create(
            name = name,
            price=price,
            quantity=quantity,
            total=total
        )
        return redirect('recepts')

    queryset = Receipt.objects.all()

    if request.GET.get('search'):
        queryset = queryset.filter(
            name__icontains=request.GET.get('search'))
        
     
    total_sum = sum(receipt.total for receipt in queryset)

    context = {'receipts': queryset, 'total_sum': total_sum}
    return render(request, 'pdf.html', context)
