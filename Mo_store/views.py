from django.shortcuts import render, redirect, get_object_or_404
from .models import Buy, product
from django.views.generic import ListView, View
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login




class detail(View):
    template_name = "mo/buy_list.html"
    
    def get(self,request,pk):
     product_obj=get_object_or_404(product,pk=pk)
     context={"detail":product_obj}
     return render(request,self.template_name,context)
    

    def post(self,request,pk):
       name=request.POST.get("name")
       mobile=request.POST.get("mobile")
       addrse=request.POST.get("addrse")
       product_obj=get_object_or_404(product, pk=pk)

    
       if product_obj.stock > 0:  
          Buy.objects.create(name=name,mobile=mobile,addrse=addrse,name_product=product_obj.name,price_product=product_obj.price)
          product_obj.stock -= 1
          product_obj.save()
          messages.success(request, f"The product '{product_obj.name}' buy  successfully")
          return redirect("home")
       else:
            messages.error(request, "No have this product now")

            return redirect("detail", pk=pk)  
       

class Register(View):
   def get (self,request):
      return render(request,"mo/register.html") 

   def post(self,request):
      username=request.POST.get("username")
      password1=request.POST.get("password1")
      password2=request.POST.get("password2")

      if password1 != password2:
         messages.error(request,"error in password")
         return redirect("register")
      
      user=User.objects.create_user(username=username,password=password1) 
      return redirect("home")
      


            

    
class product_list(LoginRequiredMixin,ListView):
    model = product
    template_name = "mo/home.html"
    context_object_name = "home"

class login(LoginView):
   template_name="mo/login.html"
   
   
   def get_success_url(self):
        return reverse_lazy("home")

   def form_invalid(self, form):
        
        messages.error(self.request, "Invalid username or password.")
        return super().form_invalid(form)

class logout(LogoutView):
   next_page="login"



# Create your views here.
