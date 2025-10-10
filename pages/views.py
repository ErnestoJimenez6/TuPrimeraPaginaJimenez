from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse_lazy
from main.models import Autor,Categoria,Libro
from .forms import AutorForm,CategoriaForm,LibroForm
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView,DetailView,UpdateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

@login_required
def crear_autor(request):
    if request.method=="POST":
        form=AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("pages:lista-autores")
    else:
        form=AutorForm()
    return render(
        request,
        "pages/form_autor.html",
        {"form":form}
    )

@login_required
def crear_categoria(request):
    if request.method=="POST":
        form=CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("pages:lista-categorias")
    else:
        form=CategoriaForm()
    return render(
        request,
        "pages/form_categoria.html",
        {"form": form}
    )

@login_required
def crear_libro(request):
    if request.method=="POST":
        form=LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("pages:lista-libros")
    else:
        form=LibroForm()
    return render(
        request,
        "pages/form_libro.html",
        {"form":form}
    )

def buscar_libro(request):
    query=request.GET.get("q")
    resultados=[]
    if query:
        resultados=Libro.objects.filter(titulo__icontains=query)
    return render(
        request,
        "pages/buscar_libro.html",
        {
            "resultados":resultados,
            "query":query
        }
    )

def lista_autores(request):
    autores=Autor.objects.all()
    return render(
        request,
        "pages/lista_autores.html", 
        {"autores":autores}
    )

def lista_categorias(request):
    categorias=Categoria.objects.all()
    return render(
        request,
        "pages/lista_categorias.html",
        {"categorias":categorias}
    )

class LibroListView(ListView):
    model=Libro
    template_name='pages/lista_libros.html'
    context_object_name='libros'

def detalle_autor(
        request,
        autor_id
    ):
    autor=get_object_or_404(
        Autor,
        id=autor_id
    )
    return render(
        request,
        "pages/detalle_autor.html",
        {"autor":autor}
    )

def detalle_categoria(
        request,
        categoria_id
    ):
    categoria=get_object_or_404(
        Categoria,
        id=categoria_id
    )
    return render(
        request,
        "pages/detalle_categoria.html",
        {"categoria":categoria}
    )

class LibroDetailView(
    LoginRequiredMixin,
    DetailView
):
    model=Libro
    template_name='pages/detalle_libro.html'
    context_object_name='libro'

class LibroUpdateView(
    LoginRequiredMixin,
    UpdateView
):
    model=Libro
    form_class=LibroForm
    template_name='pages/form_libro.html'
    success_url=reverse_lazy('pages:lista-libros')


class LibroDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model=Libro
    template_name='pages/confirm_delete.html'
    success_url=reverse_lazy('pages:lista-libros')