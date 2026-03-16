from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from .models import Feature

# Create your views here.
def index(request):

   features = Feature.objects.all()

   return render(request, 'index.html', {'features': features})

def counter(request):
   text = request.POST['text']
   amount_of_words = len(text.split())
   return render(request, 'counter.html' , {'amount': amount_of_words})

def register(request):
   if request.method == 'POST':
      username = request.POST['username']
      email = request.POST['email']
      password = request.POST['password']
      password2 = request.POST['password2']

      if password == password2:
         if User.objects.filter(email=email).exists():
            print('Email already used')
            return redirect('register')
         elif User.objects.filter(username=username).exists():
            print('Username already used')
            return redirect('register')
         else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            print('User created')
            return redirect('login')
      else:
         print('Passwords do not match')
         return redirect('register')
   else:
      return render(request, 'register.html')

def login(request):
   if request.method == 'POST':
      username = request.POST['username']
      password = request.POST['password']

      user = auth.authenticate(username=username, password=password)

      if user is not None:
         auth.login(request, user)
         return redirect('/')
      else:
         print('Invalid credentials')
         return redirect('login')
   else:
      return render(request, 'login.html')
   
def logout(request):
   auth.logout(request)
   return redirect('index')