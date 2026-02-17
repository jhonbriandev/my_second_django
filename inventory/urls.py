from django.urls import path
from .views import (create_product, delete_product ,view_product,edit_product,view_category, 
create_category,view_supplier,edit_supplier,delete_supplier,create_supplier,delete_category,edit_category)


urlpatterns = [
    path('',view_product, name='list_product'),
    path('create/',create_product, name = 'create_product'),
    path('edit/<int:id>/',edit_product, name= 'edit_product'),
    path('delete/<int:id>/',delete_product, name = 'delete_product'),

    path('category/',view_category, name= 'list_category'),
    path('category/create/',create_category, name= 'create_category'),
    path('category/edit/<int:id>/',edit_category, name= 'edit_category'),
    path('category/delete/<int:id>/',delete_category, name= 'delete_category'),

    path('supplier/',view_supplier, name= 'list_supplier'),
    path('supplier/create/',create_supplier, name= 'create_supplier'),
    path('supplier/edit/<int:id>/',edit_supplier, name= 'edit_supplier'),
    path('supplier/delete/<int:id>/',delete_supplier, name= 'delete_supplier'),
]