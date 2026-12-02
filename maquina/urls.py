from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'maquina'

router = DefaultRouter()
router.register(r'equipos', views.EquipoViewSet)
router.register(r'mantenimientos', views.MantenimientoViewSet)

urlpatterns = [
    path('', views.lista_equipos, name='lista_equipos'),
    path('api/', include(router.urls)),
]
