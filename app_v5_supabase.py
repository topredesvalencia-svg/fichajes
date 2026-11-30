"""
REGISTRO DE JORNADA LABORAL - TopRedesValencia v5
CON SUPABASE - BASE DE DATOS PROFESIONAL EN LA NUBE
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from supabase import create_client, Client
import os

# ============= CONFIG =============
st.set_page_config(page_title="Registro de Jornada", page_icon="🐾", layout="wide")

# ============= SUPABASE CONFIG =============
@st.cache_resource
def init_supabase() -> Client:
    """Inicializar cliente Supabase"""
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception as e:
        st.error(f"❌ Error conectando a Supabase: {e}")
        st.info("Verifica que SUPABASE_URL y SUPABASE_KEY estén en secrets.toml")
        st.stop()

supabase: Client = init_supabase()

# ============= FUNCIONES SUPABASE =============

def cargar_usuarios():
    """Cargar usuarios desde Supabase"""
    try:
        response = supabase.table("usuarios").select("*").execute()
        usuarios = {}
        for row in response.data:
            usuarios[row["usuario"]] = {
                "contraseña": row["contraseña"],
                "activo": row["activo"],
                "fecha_registro": row["fecha_registro"]
            }
        return usuarios
    except Exception as e:
        st.error(f"❌ Error cargando usuarios: {e}")
        return {}

def guardar_usuario(usuario, contraseña):
    """Guardar nuevo usuario"""
    try:
        supabase.table("usuarios").insert({
            "usuario": usuario,
            "contraseña": contraseña,
            "activo": True,
            "fecha_registro": datetime.now().strftime("%Y-%m-%d")
        }).execute()
        return True
    except Exception as e:
        st.error(f"❌ Error guardando usuario: {e}")
        return False

def cargar_datos_usuario(usuario):
    """Cargar jornadas del usuario"""
    try:
        response = supabase.table("jornadas").select("*").eq("usuario", usuario).order("fecha", desc=True).execute()
        
        if not response.data:
            return pd.DataFrame(columns=['Fecha', 'Entrada', 'Salida', 'Horas', 'Ubicacion'])
        
        df = pd.DataFrame(response.data)
        
        # Seleccionar columnas relevantes
        df = df[['fecha', 'entrada', 'salida', 'horas', 'ubicacion']]
        df.columns = ['Fecha', 'Entrada', 'Salida', 'Horas', 'Ubicacion']
        
        return df
    
    except Exception as e:
        st.error(f"❌ Error cargando datos: {e}")
        return pd.DataFrame(columns=['Fecha', 'Entrada', 'Salida', 'Horas', 'Ubicacion'])

def guardar_jornada(usuario, fecha, entrada, salida, horas, ubicacion):
    """Guardar nueva jornada"""
    try:
        supabase.table("jornadas").insert({
            "usuario": usuario,
            "fecha": fecha,
            "entrada": entrada,
            "salida": salida,
            "horas": horas,
            "ubicacion": ubicacion
        }).execute()
        return True
    except Exception as e:
        st.error(f"❌ Error guardando jornada: {e}")
        return False

def formato_cronometro(segundos):
    h = int(segundos // 3600)
    m = int((segundos % 3600) // 60)
    s = int(segundos % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def calcular_horas_semanales(df_usuario):
    """Calcula horas por semana"""
    if df_usuario.empty:
        return pd.DataFrame()
    
    df_usuario['Fecha'] = pd.to_datetime(df_usuario['Fecha'])
    df_usuario['Semana'] = df_usuario['Fecha'].dt.isocalendar().week
    df_usuario['Año'] = df_usuario['Fecha'].dt.year
    
    horas_por_semana = df_usuario.groupby(['Año', 'Semana']).agg({
        'Horas': 'sum',
        'Fecha': ['min', 'max', 'count']
    }).round(2)
    
    horas_por_semana.columns = ['Total_Horas', 'Fecha_Inicio', 'Fecha_Fin', 'Jornadas']
    horas_por_semana['Extras'] = (horas_por_semana['Total_Horas'] - 40).apply(lambda x: max(0, x))
    horas_por_semana['Deficit'] = (40 - horas_por_semana['Total_Horas']).apply(lambda x: max(0, x))
    horas_por_semana['Estado'] = horas_por_semana.apply(
        lambda row: f"+{row['Extras']:.2f}h extras" if row['Extras'] > 0 
        else f"-{row['Deficit']:.2f}h falta" if row['Deficit'] > 0 
        else "✅ 40h exactas",
        axis=1
    )
    
    return horas_por_semana.reset_index()

import io

UBICACIONES = [
    "Bétera (Oficina)",
    "Valencia",
    "Castellón",
    "Alicante",
    "En ruta",
    "Teletrabajo",
    "Otro"
]

# ============= SESSION STATE =============
if "usuario_logeado" not in st.session_state:
    st.session_state.usuario_logeado = None
if "es_admin" not in st.session_state:
    st.session_state.es_admin = False
if "cronometro_activo" not in st.session_state:
    st.session_state.cronometro_activo = False
if "tiempo_inicio" not in st.session_state:
    st.session_state.tiempo_inicio = None
if "tiempo_pausado" not in st.session_state:
    st.session_state.tiempo_pausado = 0

# ============= HEADER =============
st.markdown("<h1 style='text-align: center; color: #E5309F;'>🐾 Registro de Jornada</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #999;'>TopRedesValencia - Sistema de Control de Jornada | 🗄️ Supabase</p>", unsafe_allow_html=True)

# ============= LOGIN =============
if not st.session_state.usuario_logeado:
    st.divider()
    
    tab_login, tab_crear = st.tabs(["🔓 INICIAR SESIÓN", "📝 CREAR CUENTA"])
    
    with tab_login:
        col_vacio, col_centro, col_vacio2 = st.columns([1, 2, 1])
        
        with col_centro:
            st.markdown("### 👤 Usuario")
            usuario_login = st.text_input("Nombre", placeholder="juan", key="login_usuario")
            password_login = st.text_input("Contraseña", type="password", placeholder="••••••••", key="login_pass")
            
            if st.button("✅ ENTRAR", type="primary", use_container_width=True, key="btn_login"):
                usuarios = cargar_usuarios()
                if usuario_login in usuarios and usuarios[usuario_login]["contraseña"] == password_login:
                    st.session_state.usuario_logeado = usuario_login
                    st.session_state.es_admin = False
                    st.rerun()
                else:
                    st.error("❌ Usuario o contraseña incorrectos")
            
            st.divider()
            
            st.markdown("### 🔐 Acceso Admin")
            admin_password = st.text_input("Contraseña admin", type="password", placeholder="••••••••", key="admin_pass_login")
            
            if st.button("🔓 ENTRAR COMO ADMIN", type="primary", use_container_width=True, key="btn_admin_login"):
                if admin_password == "admin123":
                    st.session_state.usuario_logeado = "ADMIN"
                    st.session_state.es_admin = True
                    st.rerun()
                else:
                    st.error("❌ Contraseña admin incorrecta")
    
    with tab_crear:
        col_vacio, col_centro, col_vacio2 = st.columns([1, 2, 1])
        
        with col_centro:
            st.markdown("### 📝 Crear Cuenta")
            nuevo_usuario = st.text_input("Nombre de usuario", placeholder="juan", key="crear_usuario")
            nueva_password = st.text_input("Contraseña", type="password", placeholder="••••••••", key="crear_pass1")
            nueva_password_conf = st.text_input("Confirmar contraseña", type="password", placeholder="••••••••", key="crear_pass2")
            
            if st.button("✅ CREAR CUENTA", type="primary", use_container_width=True, key="btn_crear_cuenta"):
                usuarios = cargar_usuarios()
                if nuevo_usuario in usuarios:
                    st.error("❌ El usuario ya existe")
                elif nueva_password != nueva_password_conf:
                    st.error("❌ Las contraseñas no coinciden")
                elif len(nueva_password) < 4:
                    st.error("❌ Contraseña muy corta (mínimo 4 caracteres)")
                else:
                    if guardar_usuario(nuevo_usuario, nueva_password):
                        st.success("✅ Cuenta creada. Ahora inicia sesión.")
                    else:
                        st.error("❌ Error al crear cuenta")

# ============= PANEL PRINCIPAL LOGEADO =============
else:
    col_user, col_spacer, col_hora = st.columns([1, 3, 1])
    with col_user:
        st.markdown(f"**👤 {st.session_state.usuario_logeado}**")
        if st.button("🚪 Salir", key="btn_salir"):
            st.session_state.usuario_logeado = None
            st.session_state.es_admin = False
            st.rerun()
    with col_hora:
        st.markdown(f"**{datetime.now().strftime('%d/%m/%Y %H:%M')}**")
    
    st.divider()
    
    # ============= PANEL ADMIN =============
    if st.session_state.es_admin:
        tab_usuarios, tab_registros, tab_semanal = st.tabs(["👥 Gestión de Usuarios", "📊 Ver Registros", "⏱️ Control Semanal"])
        
        with tab_usuarios:
            st.markdown("### 👥 Usuarios Registrados")
            
            usuarios = cargar_usuarios()
            
            if usuarios:
                data = []
                for user, info in usuarios.items():
                    estado = "✅ Activo" if info.get("activo") else "❌ Inactivo"
                    data.append({"Usuario": user, "Estado": estado, "Fecha Registro": info.get("fecha_registro", "N/A")})
                
                df_usuarios = pd.DataFrame(data)
                st.dataframe(df_usuarios, use_container_width=True, hide_index=True)
            else:
                st.info("No hay usuarios registrados")
            
            st.divider()
            st.markdown("### ➕ Crear Nuevo Usuario")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                nuevo_user_admin = st.text_input("Nombre usuario", placeholder="juan", key="admin_nuevo_user")
            with col2:
                nueva_pass_admin = st.text_input("Contraseña", type="password", placeholder="••••••••", key="admin_nueva_pass")
            with col3:
                st.write("")
                if st.button("✅ CREAR", type="primary", use_container_width=True, key="btn_admin_crear"):
                    usuarios = cargar_usuarios()
                    if nuevo_user_admin and nueva_pass_admin:
                        if nuevo_user_admin in usuarios:
                            st.error("❌ El usuario ya existe")
                        else:
                            if guardar_usuario(nuevo_user_admin, nueva_pass_admin):
                                st.success(f"✅ Usuario '{nuevo_user_admin}' creado exitosamente")
                                st.rerun()
                    else:
                        st.error("⚠️ Completa todos los campos")
        
        with tab_registros:
            st.markdown("### 📊 Registros de Jornadas")
            
            usuarios = cargar_usuarios()
            usuarios_lista = [u for u in usuarios.keys() if u != "ADMIN"]
            
            if usuarios_lista:
                tab_todos, tab_individual = st.tabs(["👥 Todos los Usuarios", "👤 Usuario Individual"])
                
                with tab_todos:
                    st.markdown("#### 📋 Todas las Jornadas Registradas")
                    
                    try:
                        response = supabase.table("jornadas").select("*").order("fecha", desc=True).execute()
                        
                        if response.data:
                            df_combinado = pd.DataFrame(response.data)
                            df_combinado = df_combinado[['usuario', 'fecha', 'entrada', 'salida', 'horas', 'ubicacion']]
                            df_combinado.columns = ['Usuario', 'Fecha', 'Entrada', 'Salida', 'Horas', 'Ubicacion']
                            
                            st.dataframe(df_combinado, use_container_width=True, hide_index=True)
                            
                            st.divider()
                            col1, col2, col3, col4 = st.columns(4)
                            col1.metric("👥 Usuarios Activos", len(usuarios_lista))
                            col2.metric("📋 Total Jornadas", len(df_combinado))
                            col3.metric("⏱️ Total Horas", f"{df_combinado['Horas'].sum():.2f}h")
                            col4.metric("📊 Promedio", f"{df_combinado['Horas'].mean():.2f}h")
                        else:
                            st.info("Sin jornadas registradas aún")
                    except Exception as e:
                        st.error(f"Error: {e}")
                
                with tab_individual:
                    st.markdown("#### 👤 Filtrar por Usuario")
                    
                    usuario_sel = st.selectbox("Selecciona un usuario", usuarios_lista, key="admin_select_usuario")
                    
                    df = cargar_datos_usuario(usuario_sel)
                    
                    if not df.empty:
                        st.dataframe(df, use_container_width=True, hide_index=True)
                        col1, col2, col3 = st.columns(3)
                        col1.metric("📋 Total Jornadas", len(df))
                        col2.metric("⏱️ Total Horas", f"{df['Horas'].sum():.2f}h")
                        col3.metric("📊 Promedio", f"{df['Horas'].mean():.2f}h")
                    else:
                        st.info(f"Sin jornadas para {usuario_sel}")
        
        with tab_semanal:
            st.markdown("### ⏱️ Control Semanal (40h/semana)")
            
            usuarios = cargar_usuarios()
            usuarios_lista = [u for u in usuarios.keys() if u != "ADMIN"]
            
            if usuarios_lista:
                tab_todas_sem, tab_usuario_sem = st.tabs(["👥 Resumen Global", "👤 Por Usuario"])
                
                with tab_todas_sem:
                    todas_semanas = []
                    for usuario in usuarios_lista:
                        df = cargar_datos_usuario(usuario)
                        if not df.empty:
                            df_sem = calcular_horas_semanales(df.copy())
                            if not df_sem.empty:
                                df_sem['Usuario'] = usuario
                                todas_semanas.append(df_sem)
                    
                    if todas_semanas:
                        df_todas = pd.concat(todas_semanas, ignore_index=True)
                        df_todas['Fecha_Inicio'] = pd.to_datetime(df_todas['Fecha_Inicio']).dt.strftime('%Y-%m-%d')
                        df_todas['Fecha_Fin'] = pd.to_datetime(df_todas['Fecha_Fin']).dt.strftime('%Y-%m-%d')
                        
                        columnas_orden = ['Año', 'Semana', 'Usuario', 'Fecha_Inicio', 'Fecha_Fin', 'Jornadas', 'Total_Horas', 'Extras', 'Deficit', 'Estado']
                        df_todas = df_todas[columnas_orden].sort_values(['Año', 'Semana', 'Usuario'], ascending=[False, False, True])
                        
                        st.dataframe(df_todas, use_container_width=True, hide_index=True)
                        
                        st.divider()
                        col1, col2, col3, col4 = st.columns(4)
                        col1.metric("⏱️ Total Horas", f"{df_todas['Total_Horas'].sum():.2f}h")
                        col2.metric("⚡ Total Extras", f"{df_todas['Extras'].sum():.2f}h")
                        col3.metric("❌ Total Déficit", f"{df_todas['Deficit'].sum():.2f}h")
                        col4.metric("📊 Promedio", f"{df_todas['Total_Horas'].mean():.2f}h")
                
                with tab_usuario_sem:
                    usuario_sel = st.selectbox("Selecciona usuario", usuarios_lista, key="admin_select_usuario_semanal")
                    df = cargar_datos_usuario(usuario_sel)
                    
                    if not df.empty:
                        df_sem = calcular_horas_semanales(df.copy())
                        if not df_sem.empty:
                            df_sem['Fecha_Inicio'] = pd.to_datetime(df_sem['Fecha_Inicio']).dt.strftime('%Y-%m-%d')
                            df_sem['Fecha_Fin'] = pd.to_datetime(df_sem['Fecha_Fin']).dt.strftime('%Y-%m-%d')
                            st.dataframe(df_sem, use_container_width=True, hide_index=True)
                            st.divider()
                            col1, col2, col3, col4 = st.columns(4)
                            col1.metric("⏱️ Total Horas", f"{df_sem['Total_Horas'].sum():.2f}h")
                            col2.metric("⚡ Extras", f"{df_sem['Extras'].sum():.2f}h")
                            col3.metric("❌ Déficit", f"{df_sem['Deficit'].sum():.2f}h")
                            col4.metric("Promedio", f"{df_sem['Total_Horas'].mean():.2f}h")
    
    # ============= PANEL USUARIO NORMAL =============
    else:
        tab_crono, tab_manual, tab_historial, tab_resumen_sem = st.tabs(["⏱️ CRONÓMETRO", "📝 MANUAL", "📊 HISTORIAL", "📊 RESUMEN SEMANAL"])
        
        with tab_crono:
            st.markdown("### ⏱️ Cronómetro de Jornada")
            
            if st.session_state.cronometro_activo and st.session_state.tiempo_inicio:
                tiempo_total = (datetime.now() - st.session_state.tiempo_inicio).total_seconds() + st.session_state.tiempo_pausado
            else:
                tiempo_total = st.session_state.tiempo_pausado
            
            st.markdown(f"<h1 style='text-align: center; color: #E5309F; font-family: monospace; font-size: 72px;'>{formato_cronometro(tiempo_total)}</h1>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("▶️ INICIAR", use_container_width=True, type="primary", key="btn_iniciar"):
                    st.session_state.cronometro_activo = True
                    if st.session_state.tiempo_pausado == 0:
                        st.session_state.tiempo_inicio = datetime.now()
                    else:
                        st.session_state.tiempo_inicio = datetime.now() - timedelta(seconds=st.session_state.tiempo_pausado)
                    st.rerun()
            
            with col2:
                if st.button("⏸️ PAUSAR", use_container_width=True, disabled=not st.session_state.cronometro_activo, key="btn_pausar"):
                    if st.session_state.cronometro_activo and st.session_state.tiempo_inicio:
                        st.session_state.tiempo_pausado = (datetime.now() - st.session_state.tiempo_inicio).total_seconds()
                        st.session_state.cronometro_activo = False
                        st.session_state.tiempo_inicio = None
                        st.rerun()
            
            with col3:
                if st.button("🔄 REINICIAR", use_container_width=True, key="btn_reiniciar"):
                    st.session_state.cronometro_activo = False
                    st.session_state.tiempo_inicio = None
                    st.session_state.tiempo_pausado = 0
                    st.rerun()
            
            st.divider()
            
            col_ubi1, col_ubi2 = st.columns([2, 1])
            with col_ubi1:
                ubicacion_crono = st.selectbox("📍 Ubicación", UBICACIONES, key="crono_ubicacion")
            with col_ubi2:
                if ubicacion_crono == "Otro":
                    ubicacion_crono = st.text_input("Especifica", placeholder="Ej: Casa", key="crono_ubicacion_custom")
            
            if st.button("✅ REGISTRAR JORNADA", use_container_width=True, type="primary", key="btn_registrar_crono"):
                if tiempo_total > 0:
                    horas = round(tiempo_total / 3600, 2)
                    ahora = datetime.now()
                    entrada = (ahora - timedelta(seconds=tiempo_total)).strftime("%H:%M")
                    salida = ahora.strftime("%H:%M")
                    
                    if guardar_jornada(st.session_state.usuario_logeado, ahora.strftime("%Y-%m-%d"), entrada, salida, horas, ubicacion_crono or "Sin especificar"):
                        st.session_state.tiempo_pausado = 0
                        st.session_state.cronometro_activo = False
                        st.success(f"✅ ¡Jornada registrada! ({horas}h)")
                        st.rerun()
            
            if st.session_state.cronometro_activo:
                import time
                time.sleep(0.2)
                st.rerun()
        
        with tab_manual:
            st.markdown("### 📝 Registro Manual")
            col1, col2 = st.columns(2)
            with col1:
                fecha_manual = st.date_input("Fecha", key="manual_fecha")
                entrada_manual = st.time_input("Entrada", value=datetime.strptime("08:00", "%H:%M").time(), key="manual_entrada")
            with col2:
                salida_manual = st.time_input("Salida", value=datetime.strptime("17:30", "%H:%M").time(), key="manual_salida")
            
            st.divider()
            
            col_ubi1, col_ubi2 = st.columns([2, 1])
            with col_ubi1:
                ubicacion_manual = st.selectbox("📍 Ubicación", UBICACIONES, key="manual_ubicacion")
            with col_ubi2:
                if ubicacion_manual == "Otro":
                    ubicacion_manual = st.text_input("Especifica", placeholder="Ej: Casa", key="manual_ubicacion_custom")
            
            if st.button("✅ REGISTRAR", use_container_width=True, type="primary", key="btn_registrar_manual"):
                entrada_dt = datetime.combine(fecha_manual, entrada_manual)
                salida_dt = datetime.combine(fecha_manual, salida_manual)
                horas = round((salida_dt - entrada_dt).total_seconds() / 3600, 2)
                
                if horas > 0:
                    if guardar_jornada(st.session_state.usuario_logeado, fecha_manual.strftime("%Y-%m-%d"), entrada_manual.strftime("%H:%M"), salida_manual.strftime("%H:%M"), horas, ubicacion_manual or "Sin especificar"):
                        st.success(f"✅ Jornada registrada ({horas}h)")
                        st.rerun()
                else:
                    st.error("❌ Salida debe ser posterior a entrada")
        
        with tab_historial:
            st.markdown("### 📊 Mi Historial")
            df = cargar_datos_usuario(st.session_state.usuario_logeado)
            if not df.empty:
                st.dataframe(df, use_container_width=True)
                col1, col2, col3 = st.columns(3)
                col1.metric("Jornadas", len(df))
                col2.metric("Total Horas", f"{df['Horas'].sum():.2f}h")
                col3.metric("Promedio", f"{df['Horas'].mean():.2f}h")
            else:
                st.info("Sin jornadas registradas")
        
        with tab_resumen_sem:
            st.markdown("### 📊 Resumen Semanal (40h/semana)")
            df = cargar_datos_usuario(st.session_state.usuario_logeado)
            if not df.empty:
                df_sem = calcular_horas_semanales(df.copy())
                if not df_sem.empty:
                    df_sem['Fecha_Inicio'] = pd.to_datetime(df_sem['Fecha_Inicio']).dt.strftime('%Y-%m-%d')
                    df_sem['Fecha_Fin'] = pd.to_datetime(df_sem['Fecha_Fin']).dt.strftime('%Y-%m-%d')
                    st.dataframe(df_sem, use_container_width=True, hide_index=True)
                    st.divider()
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Total Horas", f"{df_sem['Total_Horas'].sum():.2f}h")
                    col2.metric("Extras", f"{df_sem['Extras'].sum():.2f}h")
                    col3.metric("Déficit", f"{df_sem['Deficit'].sum():.2f}h")
                    col4.metric("Promedio", f"{df_sem['Total_Horas'].mean():.2f}h")
            else:
                st.info("Sin jornadas registradas")

st.divider()
st.caption("🐾 TopRedesValencia - Sistema de Jornada | v5.0 | Supabase 🗄️")
