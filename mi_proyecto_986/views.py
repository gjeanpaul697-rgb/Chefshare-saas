from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from .models import PerfilUsuario

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from django.http import HttpResponse
from django.utils import timezone
import datetime

def registrar_usuario(request):
    if request.method == 'POST':
        correo = request.POST.get('email')
        contrasena = request.POST.get('password')
        
        if User.objects.filter(email=correo).exists():
            return render(request, 'cuenta.html', {'error': 'Este correo electrónico ya está registrado.'})
        else:
            usuario = User.objects.create_user(username=correo, email=correo, password=contrasena)
            login(request, usuario)
            return redirect('enlace')
            
    return render(request, 'cuenta.html')


def enlace(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            perfil, created = PerfilUsuario.objects.get_or_create(usuario=request.user)
            

            codigo_ingresado = request.POST.get('codigo') 
            
            perfil.codigo_pago = codigo_ingresado
            perfil.es_premium = True
            perfil.save() 
            
            return redirect('recetas_premium')
        else:
            return redirect('cuenta')

    if request.user.is_authenticated:
        perfil, created = PerfilUsuario.objects.get_or_create(usuario=request.user)
        if perfil.es_premium:
            return redirect('recetas_premium')

    return render(request, 'enlace.html')


def recetas_premium(request):
    if request.user.is_authenticated:
        perfil, created = PerfilUsuario.objects.get_or_create(usuario=request.user)
        if perfil.es_premium:
            return render(request, 'recetas_premium.html')
            
    return redirect('enlace')


def iniciar_sesion_directo(request):
    error = None
    if request.method == 'POST':
        correo = request.POST.get('email')
        contrasena = request.POST.get('password')
        
        usuario = authenticate(request, username=correo, password=contrasena)
        
        if usuario is not None:
            login(request, usuario)
            perfil, created = PerfilUsuario.objects.get_or_create(usuario=usuario)
            if perfil.es_premium:
                return redirect('recetas_premium')
            else:
                return redirect('enlace')
        else:
            error = "Correo electrónico o contraseña incorrectos."
            
    return render(request, 'login.html', {'error': error})


def exportar_usuarios_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Reporte Premium"
    
    ws.views.sheetView[0].showGridLines = True

    hora_actual = timezone.now() - datetime.timedelta(hours=4)
    fecha_reporte_str = hora_actual.strftime('%d/%m/%Y %I:%M %p')


    fuente_titulo = Font(name='Calibri', size=14, bold=True, color='1D6F42')
    fuente_fecha = Font(name='Calibri', size=10, italic=True, color='555555')
    fuente_header = Font(name='Calibri', size=11, bold=True, color='FFFFFF')
    fuente_datos = Font(name='Calibri', size=11, color='000000')
    
    relleno_header = PatternFill(start_color='1D6F42', end_color='1D6F42', fill_type='solid')
    relleno_par = PatternFill(start_color='F2F9F5', end_color='F2F9F5', fill_type='solid')
    
    alineacion_centrada = Alignment(horizontal='center', vertical='center', wrap_text=True)
    alineacion_izquierda = Alignment(horizontal='left', vertical='center')
    
    borde_delgado = Border(
        left=Side(style='thin', color='CCCCCC'),
        right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),
        bottom=Side(style='thin', color='CCCCCC')
    )

    ws['A1'] = "REPORTE DE USUARIOS PREMIUM"
    ws['A1'].font = fuente_titulo
    ws['A2'] = f"Generado el: {fecha_reporte_str}"
    ws['A2'].font = fuente_fecha
    ws.append([])

    headers = ['ID Usuario', 'Correo Electrónico', 'Código Pago Móvil', 'Fecha de Registro']
    ws.append(headers)
    
    for cell in ws[4]:
        cell.font = fuente_header
        cell.fill = relleno_header
        cell.alignment = alineacion_centrada
        cell.border = borde_delgado
    ws.row_dimensions[4].height = 28

    perfiles = PerfilUsuario.objects.all()
    fila_inicio = 5

    for i, perfil in enumerate(perfiles, start=fila_inicio):
        correo = perfil.usuario.email if perfil.usuario else "Sin correo"
        id_usuario = perfil.usuario.id if perfil.usuario else "N/A"
        
        if perfil.usuario and perfil.usuario.date_joined:
            fecha_reg = (perfil.usuario.date_joined - datetime.timedelta(hours=4)).strftime('%d/%m/%Y %I:%M %p')
        else:
            fecha_reg = "N/A"
            
        codigo = perfil.codigo_pago if perfil.codigo_pago else "No registrado"

        ws.append([id_usuario, correo, codigo, fecha_reg])
        
        for col_idx, cell in enumerate(ws[i], start=1):
            cell.font = fuente_datos
            cell.border = borde_delgado
            if col_idx == 2:
                cell.alignment = alineacion_izquierda
            else:
                cell.alignment = alineacion_centrada
                
            if i % 2 == 0:
                cell.fill = relleno_par
                
        ws.row_dimensions[i].height = 22


    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            if cell.row < 4:
                continue
            if cell.value:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = max(max_len + 5, 15)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="usuarios_premium.xlsx"'
    wb.save(response)
    return response