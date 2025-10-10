from django import forms
from main.models import Autor,Categoria,Libro

class AutorForm(forms.ModelForm):
    class Meta:
        model=Autor
        fields='__all__'
        widgets={
            'birth_date':forms.DateInput(attrs={'type':'date'})
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model=Categoria
        fields='__all__'

class LibroForm(forms.ModelForm):
    class Meta:
        model=Libro
        fields='__all__'
        widgets={
            'fecha_publicacion':forms.DateInput(attrs={'type':'date'})
        }