from djongo import models

class Producto(models.Model):
    _id = models.ObjectIdField(primary_key = True)
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=255)
    precio = models.FloatField()
    stock = models.IntegerField()
    disponible = models.BooleanField(default=True)

    @property
    def pk(self):
        return str(self._id)

    