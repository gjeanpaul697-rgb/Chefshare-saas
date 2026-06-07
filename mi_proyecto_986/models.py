from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    # Relacionamos el perfil directamente con el usuario de Django
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    # Guardamos si ya pagó el premium (por defecto empieza en False)
    es_premium = models.BooleanField(default=False)
    # Guardamos los 4 dígitos del pago móvil
    codigo_pago = models.CharField(max_length=10, blank=True, null=True, default="No registrado")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def __str__(self):
        return f"Perfil de {self.usuario.username} - Premium: {self.es_premium}"