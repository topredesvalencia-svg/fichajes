"""
SCRIPT PARA GENERAR DATOS DE PRUEBA - NOVIEMBRE 2026
Ray, Dulce, Juan
Horario: L-J 8:00-17:30 (9.5h), V 8:00-14:30 (6.5h)
Ubicaciones variadas
"""

from supabase import create_client, Client
from datetime import datetime, timedelta
import random

# ============= REEMPLAZAR CON TUS CLAVES =============
SUPABASE_URL = "https://tu-proyecto.supabase.co"
SUPABASE_KEY = "tu-anon-key-aqui"

# ============= CONECTAR =============
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# ============= DATOS =============
UBICACIONES = [
    "Bétera (Oficina)",
    "Valencia",
    "Castellón",
    "Alicante",
    "En ruta",
    "Teletrabajo"
]

# Enero 2026: inicio de Ray
# Noviembre: Ray completo, Dulce, Juan

# ============= FUNCIÓN PARA GENERAR DATOS =============

def generar_datos_noviembre():
    """Generar jornadas de Noviembre 2026 para Ray, Dulce, Juan"""
    
    usuarios = ["Ray", "Dulce", "Juan"]
    
    # Crear usuarios si no existen
    print("🔄 Creando usuarios...")
    for user in usuarios:
        try:
            supabase.table("usuarios").insert({
                "usuario": user,
                "contraseña": "1234",
                "activo": True,
                "fecha_registro": "2026-01-01"
            }).execute()
            print(f"✅ Usuario {user} creado")
        except:
            print(f"⚠️ Usuario {user} ya existe (está bien)")
    
    # Generar jornadas para Noviembre 2026
    print("\n🔄 Generando jornadas de Noviembre...")
    
    # Noviembre 2026 comienza el viernes 30 de octubre (semana anterior)
    # Semanas laborales:
    # - 2-8 nov (L-V)
    # - 9-15 nov (L-V)
    # - 16-22 nov (L-V)
    # - 23-29 nov (L-V)
    # - 30 nov (L)
    
    # Viernes en noviembre: 1, 8, 15, 22, 29
    # Lunes: 2, 9, 16, 23, 30
    # Martes: 3, 10, 17, 24
    # Miércoles: 4, 11, 18, 25
    # Jueves: 5, 12, 19, 26
    
    jornadas_a_insertar = []
    
    for usuario in usuarios:
        # Generar jornadas para Nov 2026
        
        # Semana 1: 2-8 Nov (L-J: 2,3,4,5 | V: 1 anterior)
        # Incluir V 1 de Nov para tener 5 días
        
        # V 1 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-01",
            "entrada": "08:00",
            "salida": "14:30",
            "horas": 6.5,
            "ubicacion": random.choice(UBICACIONES)
        })
        
        # L-J 2-5 Nov
        for dia in [2, 3, 4, 5]:
            jornadas_a_insertar.append({
                "usuario": usuario,
                "fecha": f"2026-11-{dia:02d}",
                "entrada": "08:00",
                "salida": "17:30",
                "horas": 9.5,
                "ubicacion": random.choice(UBICACIONES)
            })
        
        # V 8 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-08",
            "entrada": "08:00",
            "salida": "14:30",
            "horas": 6.5,
            "ubicacion": random.choice(UBICACIONES)
        })
        
        # L-J 9-12 Nov
        for dia in [9, 10, 11, 12]:
            jornadas_a_insertar.append({
                "usuario": usuario,
                "fecha": f"2026-11-{dia:02d}",
                "entrada": "08:00",
                "salida": "17:30",
                "horas": 9.5,
                "ubicacion": random.choice(UBICACIONES)
            })
        
        # V 15 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-15",
            "entrada": "08:00",
            "salida": "14:30",
            "horas": 6.5,
            "ubicacion": random.choice(UBICACIONES)
        })
        
        # L-J 16-19 Nov
        for dia in [16, 17, 18, 19]:
            jornadas_a_insertar.append({
                "usuario": usuario,
                "fecha": f"2026-11-{dia:02d}",
                "entrada": "08:00",
                "salida": "17:30",
                "horas": 9.5,
                "ubicacion": random.choice(UBICACIONES)
            })
        
        # V 22 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-22",
            "entrada": "08:00",
            "salida": "14:30",
            "horas": 6.5,
            "ubicacion": random.choice(UBICACIONES)
        })
        
        # L-J 23-26 Nov
        for dia in [23, 24, 25, 26]:
            jornadas_a_insertar.append({
                "usuario": usuario,
                "fecha": f"2026-11-{dia:02d}",
                "entrada": "08:00",
                "salida": "17:30",
                "horas": 9.5,
                "ubicacion": random.choice(UBICACIONES)
            })
        
        # V 29 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-29",
            "entrada": "08:00",
            "salida": "14:30",
            "horas": 6.5,
            "ubicacion": random.choice(UBICACIONES)
        })
        
        # L 30 Nov
        jornadas_a_insertar.append({
            "usuario": usuario,
            "fecha": "2026-11-30",
            "entrada": "08:00",
            "salida": "17:30",
            "horas": 9.5,
            "ubicacion": random.choice(UBICACIONES)
        })
    
    # Insertar en Supabase
    print(f"📝 Insertando {len(jornadas_a_insertar)} jornadas...")
    
    for i, jornada in enumerate(jornadas_a_insertar):
        try:
            supabase.table("jornadas").insert(jornada).execute()
            print(f"✅ Jornada {i+1}/{len(jornadas_a_insertar)}: {jornada['usuario']} - {jornada['fecha']}")
        except Exception as e:
            print(f"❌ Error en jornada {i+1}: {e}")
    
    print("\n✅ ¡Datos de prueba generados exitosamente!")
    print(f"\n📊 Resumen:")
    print(f"   - 3 usuarios (Ray, Dulce, Juan)")
    print(f"   - {len(jornadas_a_insertar) // 3} jornadas cada uno")
    print(f"   - Período: 1-30 de Noviembre 2026")
    print(f"   - Total: {len(jornadas_a_insertar)} jornadas")
    
    # Mostrar totales
    print(f"\n📈 Horas totales por usuario:")
    for usuario in usuarios:
        horas_user = sum(j["horas"] for j in jornadas_a_insertar if j["usuario"] == usuario)
        dias = len([j for j in jornadas_a_insertar if j["usuario"] == usuario])
        print(f"   - {usuario}: {horas_user:.2f}h ({dias} jornadas)")

# ============= EJECUTAR =============

if __name__ == "__main__":
    print("🚀 Generador de Datos de Prueba - TopRedesValencia")
    print("=" * 50)
    print(f"\nℹ️  IMPORTANTE:")
    print(f"   1. Reemplaza SUPABASE_URL y SUPABASE_KEY en este script")
    print(f"   2. Asegúrate de que las tablas estén creadas en Supabase")
    print(f"   3. Este script insertará 3 usuarios x ~21 jornadas c/u")
    print(f"\nℹ️  Puedes obtener las claves en:")
    print(f"   https://app.supabase.com → Tu proyecto → Settings → API")
    
    input("\nPulsa ENTER para continuar (o Ctrl+C para cancelar)...")
    
    try:
        generar_datos_noviembre()
    except Exception as e:
        print(f"\n❌ Error general: {e}")
        print(f"\n💡 Verifica que:")
        print(f"   - SUPABASE_URL es correcto")
        print(f"   - SUPABASE_KEY es el 'anon public'")
        print(f"   - Las tablas estén creadas en Supabase")
        print(f"   - Tienes conexión a internet")
