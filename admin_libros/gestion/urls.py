# gestion/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Autores (funcionales)
    path('autores/', views.lista_autores, name='autor_list'),
    path('autores/crear/', views.crear_autor, name='autor_create'),
    path('autores/<int:pk>/editar/', views.editar_autor, name='autor_update'),
    path('autores/<int:pk>/eliminar/', views.eliminar_autor, name='autor_delete'),
    path('autores/<int:pk>/', views.detalle_autor, name='autor_detail'),

    # Libros (funcionales)
    path('libros/', views.lista_libros, name='libro_list'),
    path('libros/crear/', views.crear_libro, name='libro_create'),
    path('libros/<int:pk>/editar/', views.editar_libro, name='libro_update'),
    path('libros/<int:pk>/eliminar/', views.eliminar_libro, name='libro_delete'),
    path('libros/<int:pk>/', views.detalle_libro, name='libro_detail'),
]
