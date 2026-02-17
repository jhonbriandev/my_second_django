from django.contrib import admin
from .models import*


admin.site.register(Supplier)

class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)
admin.site.register(Category, CategoryAdmin)

class ProductAdmin(admin.ModelAdmin): # Usando una istancia de mi Modelo
    list_display = ('name','description','category','supplier','stock','active') # Para mostrar en la pantalla
    list_filter = ('price_purchase','price_sales',)  # Para filtrar
    #list_editable = ('description', 'active')
    search_fields = ['name'] # Para buscar
    readonly_fields = ['expired_data'] # Esto permitira mostrar pero no editar
    #raw_id_fields = ['supplier']  # Para miles de productos:
    autocomplete_fields = ('category',) # Poder buscar en la edicion del producto a categorias
    actions = ['mark_active'] # Visualizaras en el combobox la opcion creada en @admin.action
    fieldsets = (
        ('Informacion Principal',{
            'fields':('name','description','category','supplier')

        }),
        ('Estado y precio',{
            'fields':('active','price_purchase','price_sales','stock','batch','expired_data')
        })
    )
    @admin.action(description="Mark selected products to active") # La accion de marcar los productos activos
    def mark_active(modeladmin,request,queryset):
        queryset.update(active="True")
admin.site.register(Product,ProductAdmin) # Agrupar todo lo relacionado a la instancia producto

    


