from django.contrib import admin
from .models import product,Buy
  

@admin.register(product)
class postAdmin(admin.ModelAdmin):
    list_display=["name" ,"price","image","stock"]
    
@admin.register(Buy)
class postAdmin(admin.ModelAdmin):
    list_display=["name" ,"mobile","addrse","id","name_product","price_product"]
 
    


# Register your models here.
