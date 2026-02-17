from django.contrib import admin
from .models import*

class TypeUser(admin.ModelAdmin):
    list_filter = [
        ('is_staff',admin.BooleanFieldListFilter), # Para filtrar 'is_staff' debe ser igual al campo de tu bd
        ]

admin.site.register(User,TypeUser)
