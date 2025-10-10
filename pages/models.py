from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Page(models.Model):
    titulo=models.CharField(max_length=200)
    subtitulo=models.CharField(max_length=200)
    imagen=models.ImageField(upload_to='pages/')
    fecha=models.DateField(auto_now_add=True)
    codigo=models.CharField(max_length=50)

    autor=models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.titulo
    def get_absolute_url(self):
        return reverse(
            'pages:detail',
            args=[self.pk]
        )