from django.db import models
from organizations.models import Organization

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    sku = models.CharField(max_length=50)
    cantidad = models.IntegerField(default=0)  # <-- Este campo debe existir

    def __str__(self):
        return self.nombre

class Inventario(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    bodega = models.CharField(max_length=100, default='Principal')
    cantidad = models.FloatField(default=0)
    lote = models.CharField(max_length=80, blank=True, null=True)
    fecha_vencimiento = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.producto.nombre} — {self.cantidad}"
