from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_objetos, name='lista_objetos'),
    path('<int:id>/', views.detalle_objeto, name='detalle_objeto'),
    path('nuevo/', views.crear_objeto, name='crear_objeto'),
    path('<int:id>/editar/', views.editar_objeto, name='editar_objeto'),
    path('<int:id>/eliminar/', views.eliminar_objeto, name='eliminar_objeto'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('comentario/<int:id>/eliminar/', views.eliminar_comentario, name='eliminar_comentario'),
    path('usuario/<str:username>/', views.perfil_usuario, name='perfil_usuario'),
]