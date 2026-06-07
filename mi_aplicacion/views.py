from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login
from django.contrib.auth.forms import AuthenticationForm

def iniciar_sesion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('home') 
    else:
        form = AuthenticationForm()
    return render(request, 'cuenta.html', {'form': form})

def recetas_premium(request):

    if request.user.is_authenticated and request.user.is_premium:
        return render(request, 'index.html')
    else:
        return redirect('cuenta')