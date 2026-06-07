from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
# Añadimos 'exportar_usuarios_excel' a la importación
from .views import registrar_usuario, enlace, recetas_premium, iniciar_sesion_directo, exportar_usuarios_excel

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),

    # Flujos existentes
    path('cuenta/', registrar_usuario, name='cuenta'),
    path('enlace/', enlace, name='enlace'),
    path('enlace1/', TemplateView.as_view(template_name='enlace1.html'), name='enlace1'),
    path('login/', iniciar_sesion_directo, name='login_directo'),
    path('recetas_premium/', recetas_premium, name='recetas_premium'),

    # NUEVA RUTA PARA DESCARGAR EL EXCEL
    path('recetas_premium/descargar-excel/', exportar_usuarios_excel, name='descargar_excel'),
]