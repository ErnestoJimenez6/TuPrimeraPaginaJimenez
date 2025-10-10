from django.db import models

# Autor
class Autor(models.Model):
    nombre=models.CharField(max_length=100)
    apellido=models.CharField(max_length=100)
    biografia=models.TextField(
        blank=True,
        null=True
    )
    fecha_nacimiento=models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Categoría
class Categoria(models.Model):
    nombre=models.CharField(
        max_length=100,
        unique=True
    )
    descripcion=models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nombre

# Libro
class Libro(models.Model):
    titulo=models.CharField(max_length=200)
    autor=models.ForeignKey(
        Autor,
        on_delete=models.CASCADE
    )
    categoria=models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    fecha_publicacion=models.DateField(
        null=True,
        blank=True
    )
    sinopsis=models.TextField(blank=True)
    
    def __str__(self):
        return self.titulo