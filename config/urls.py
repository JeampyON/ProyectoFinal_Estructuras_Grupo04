"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

# Importar vistas para crear alias de nombres sin namespace
from usuarios import views as usuarios_views
from turnos import views as turnos_views
from tramites import views as tramites_views
from documentos import views as documentos_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Namespaced includes (mantener para organización)
    path('usuarios/', include('usuarios.urls', namespace='usuarios')),
    path('turnos/', include('turnos.urls', namespace='turnos')),
    path('tramites/', include('tramites.urls', namespace='tramites')),
    path('rutas/', include('rutas.urls', namespace='rutas')),
    path('documentos/', include('documentos.urls', namespace='documentos')),
    path('historial/', include('historial.urls', namespace='historial')),

    # Aliases de URL sin namespace para compatibilidad con tests y código legado
    path('login/', usuarios_views.CustomLoginView.as_view(), name='login'),
    path('dashboard/', usuarios_views.dashboard_view, name='dashboard'),

    path('solicitar_turno/', turnos_views.solicitar_turno_view, name='solicitar_turno'),
    path('llamar_siguiente/', turnos_views.llamar_siguiente_view, name='llamar_siguiente'),
    path('estado_cola/', turnos_views.estado_cola_view, name='estado_cola'),

    path('solicitar_tramite/', tramites_views.solicitar_tramite_view, name='solicitar_tramite'),
    path('mis_tramites/', tramites_views.mis_tramites_view, name='mis_tramites'),
    path('detalle_tramite_admin/<int:tramite_id>/', tramites_views.detalle_tramite_admin_view, name='detalle_tramite_admin'),

    path('jerarquia/', documentos_views.jerarquia_view, name='jerarquia'),
    path('crear_nodo/', documentos_views.gestionar_nodo_view, name='crear_nodo'),

    # Redirigir la raíz del sitio al dashboard de usuarios
    path('', RedirectView.as_view(pattern_name='usuarios:dashboard', permanent=False)),
]

