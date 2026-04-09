from django.shortcuts import render, redirect
from .models import Cita, Medico

# --- VISTA 1: EL FORMULARIO DEL PACIENTE ---
def lista_citas(request):
    confirmacion = request.GET.get('enviado') == 'True'
    
    if request.method == "POST":
        print("🚀 [SISTEMA] Petición POST recibida desde el formulario.")
        
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        motivo = request.POST.get('motivo')
        
        medico_aux = Medico.objects.first()

        if medico_aux:
            Cita.objects.create(
                paciente_nombre=nombre, 
                paciente_email=email,
                motivo=motivo, 
                fecha="2026-04-10", 
                hora="08:00",       
                medico=medico_aux
            )
            print("✅ [SISTEMA] ¡Éxito! Cita guardada en la base de datos.")
            return redirect('/clinica/reservar/?enviado=True')
        else:
            print("❌ [ERROR CRÍTICO] No hay médicos creados. Entra a /admin/ y crea uno.")
            return redirect('/clinica/reservar/')

    return render(request, 'ugi_app/lista_citas.html', {'confirmacion': confirmacion})


# --- VISTA 2: EL PANEL ADMINISTRATIVO ---
def dashboard_citas(request):
    listado_citas = Cita.objects.select_related('medico').all().order_by('-id')
    
    print(f"🔵 [DASHBOARD] Cargando {listado_citas.count()} reservas registradas.")
    
    return render(request, 'ugi_app/dashboard.html', {'citas': listado_citas})