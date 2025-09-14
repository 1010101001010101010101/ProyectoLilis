# core/views.py
from django.shortcuts import render
from .models import Producto, Inventario
from django.db import models

# Imports mínimos que añadimos para proteger la vista y evitar cache/back
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache


@login_required(login_url='login')   # redirige a /accounts/login/?next=... si no está auth
@never_cache                        # evita que el navegador muestre la vista desde caché
def dashboard(request):
    productos = Producto.objects.order_by('-id')[:5]
    productos_count = Producto.objects.count()
    inventario_total = Producto.objects.aggregate(total=models.Sum('cantidad'))['total'] or 0
    pedidos_pendientes = Inventario.objects.aggregate(total=models.Sum('cantidad'))['total'] or 0
    bajo_stock = Inventario.objects.filter(cantidad__lt=5).count()
    # ventas_diarias = ... (cuando tengas el modelo)

    return render(request, 'dashboard.html', {
        'org': None,  # O elimina 'org' si no lo usas en el template
        'productos': productos,
        'productos_count': productos_count,
        'inventario_total': inventario_total,
        'pedidos_pendientes': pedidos_pendientes,
        'bajo_stock': bajo_stock,
        # 'ventas_diarias': ventas_diarias,
    })


def pendientes(request):
    productos_pendientes = Inventario.objects.filter(cantidad__gt=0)
    return render(request, 'pendientes.html', {'productos_pendientes': productos_pendientes})
