# gestion/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Autor, Libro
from .forms import AutorForm, LibroForm


# ---- AUTORES ----
class AutorListView(ListView):
    model = Autor
    template_name = 'gestion/lista_autores.html'
    context_object_name = 'autores'
    paginate_by = 20  # opcional


class AutorCreateView(CreateView):
    model = Autor
    form_class = AutorForm
    template_name = 'gestion/autor_form.html'
    success_url = reverse_lazy('autor_list')


class AutorUpdateView(UpdateView):
    model = Autor
    form_class = AutorForm
    template_name = 'gestion/autor_form.html'
    success_url = reverse_lazy('autor_list')


class AutorDeleteView(DeleteView):
    model = Autor
    template_name = 'gestion/autor_confirm_delete.html'
    success_url = reverse_lazy('autor_list')


class AutorDetailView(DetailView):
    model = Autor
    template_name = 'gestion/autor_detail.html'
    context_object_name = 'autor'


# ---- LIBROS ----
class LibroListView(ListView):
    model = Libro
    template_name = 'gestion/lista_libros.html'
    context_object_name = 'libros'
    paginate_by = 20


class LibroCreateView(CreateView):
    model = Libro
    form_class = LibroForm
    template_name = 'gestion/libro_form.html'
    success_url = reverse_lazy('libro_list')


class LibroUpdateView(UpdateView):
    model = Libro
    form_class = LibroForm
    template_name = 'gestion/libro_form.html'
    success_url = reverse_lazy('libro_list')


class LibroDeleteView(DeleteView):
    model = Libro
    template_name = 'gestion/libro_confirm_delete.html'
    success_url = reverse_lazy('libro_list')


class LibroDetailView(DetailView):
    model = Libro
    template_name = 'gestion/libro_detail.html'
    context_object_name = 'libro'


# ---- DASHBOARD (vista combinada) ----
def dashboard(request):
    """Muestra autores y libros en una sola interfaz (raíz)."""
    autores = Autor.objects.all().order_by('nombre')
    libros = Libro.objects.select_related('autor').all().order_by('-fecha_publicacion')
    context = {
        'autores': autores,
        'libros': libros,
        'total_autores': autores.count(),
        'total_libros': libros.count(),
    }
    return render(request, 'gestion/dashboard.html', context)


# ---- AUTORES ----
def lista_autores(request):
    autores = Autor.objects.all().order_by('nombre')
    return render(request, 'gestion/lista_autores.html', {'autores': autores})


def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('autor_list')
    else:
        form = AutorForm()
    return render(request, 'gestion/autor_form.html', {'form': form})


def editar_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect('autor_list')
    else:
        form = AutorForm(instance=autor)
    return render(request, 'gestion/autor_form.html', {'form': form})


def eliminar_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        autor.delete()
        return redirect('autor_list')
    return render(request, 'gestion/autor_confirm_delete.html', {'autor': autor})


def detalle_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    libros_autor = autor.libros.all()  # si el related_name='libros'
    return render(request, 'gestion/autor_detail.html', {'autor': autor, 'libros_autor': libros_autor})


# ---- LIBROS ----
def lista_libros(request):
    libros = Libro.objects.select_related('autor').all().order_by('-fecha_publicacion')
    return render(request, 'gestion/lista_libros.html', {'libros': libros})


def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('libro_list')
    else:
        form = LibroForm()
    return render(request, 'gestion/libro_form.html', {'form': form})


def editar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('libro_list')
    else:
        form = LibroForm(instance=libro)
    return render(request, 'gestion/libro_form.html', {'form': form})


def eliminar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        libro.delete()
        return redirect('libro_list')
    return render(request, 'gestion/libro_confirm_delete.html', {'libro': libro})


def detalle_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    return render(request, 'gestion/libro_detail.html', {'libro': libro})
