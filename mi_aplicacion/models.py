
from django.db import models 
from django.contrib.auth.models import User

class PremiumUser(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE, related_name='mi_aplicacion_premium_user')
    email=models.EmailField()
    is_premium=models.BooleanField(default=False)
    def __str__(self):
     return self.email  

