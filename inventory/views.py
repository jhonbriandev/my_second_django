from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from core.decorators import rol_required
from .models import Product, Category, Supplier
from .forms import ProductForm , CategoryForm, SupplierForm
from django.utils import timezone

class DateExpiredError (Exception):
    pass

@login_required
def view_product(request):
    product = Product.objects.all().order_by('name')
    return render(request,'inventory/list_product.html',{'product':product})

@login_required
@rol_required(['admin','pharmacist'])
def create_product(request):
    fecha_actual = timezone.now().date()
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list_product')
    return render(request,'inventory/create_product.html',{'form':form})

@login_required
@rol_required(['admin','pharmacist'])
def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        return redirect('list_product')

    return render(request, 'inventory/edit_product.html', {'form': form})

@login_required
@rol_required(['admin'])
def delete_product(request,id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('list_product')

 
##### CATEGORY #######
@login_required
def view_category(request):
    category = Category.objects.all().order_by('name')
    return render (request,'inventory/list_category.html',{'category':category})

@login_required
@rol_required(['admin','pharmacist'])
def create_category(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list_category')
    return render(request,'inventory/create_category.html',{'form':form})

@login_required
@rol_required(['admin','pharmacist'])
def edit_category(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)

    if form.is_valid():
        form.save()
        return redirect('list_category')

    return render(request, 'inventory/edit_category.html', {'form': form})

@login_required
@rol_required(['admin'])
def delete_category(request,id):
    category = Category.objects.get(id=id)
    category.delete()
    return redirect('list_category')

##### SUPPLIER #######
@login_required
def view_supplier(request):
    supplier = Supplier.objects.all().order_by('name')
    return render (request,'inventory/list_supplier.html',{'supplier':supplier})

@login_required
@rol_required(['admin','pharmacist'])
def create_supplier(request):
    form = SupplierForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list_supplier')
    return render(request,'inventory/create_supplier.html',{'form':form})

@login_required
@rol_required(['admin','pharmacist'])
def edit_supplier(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    form = SupplierForm(request.POST or None, instance=supplier)

    if form.is_valid():
        form.save()
        return redirect('list_supplier')

    return render(request, 'inventory/edit_supplier.html', {'form': form})

@login_required
@rol_required(['admin'])
def delete_supplier(request,id):
    supplier = Supplier.objects.get(id=id)
    supplier.delete()
    return redirect('list_supplier')