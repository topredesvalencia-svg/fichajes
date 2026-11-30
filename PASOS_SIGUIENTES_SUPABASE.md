# 🚀 PASOS SIGUIENTES - SUPABASE

## 📋 Checklist de Implementación

### PASO 1: Crear Cuenta y Proyecto Supabase ✅
**Tiempo: 5 minutos**

```
1. Ve a https://supabase.com
2. Click: "Start your project"
3. Regístrate (email + contraseña)
4. Verifica tu email
5. Crea nuevo proyecto:
   - Nombre: TopRedesValencia
   - Contraseña DB: fuerte_123
   - Región: Europe (Frankfurt)
   - Plan: Free
```

👉 **Ver detalles en:** `SETUP_SUPABASE.md` (PASO 1-2)

---

### PASO 2: Crear Tablas en Supabase ✅
**Tiempo: 2 minutos**

```
1. Ve a Supabase Dashboard
2. Click: "SQL Editor"
3. Copia y ejecuta el SQL de SETUP_SUPABASE.md (PASO 4)
4. Verifica en "Table Editor" que existan las tablas
```

👉 **Ver detalles en:** `SETUP_SUPABASE.md` (PASO 4)

---

### PASO 3: Obtener Claves API ✅
**Tiempo: 1 minuto**

```
1. En Supabase: Settings → API
2. Copia:
   - SUPABASE_URL (el URL completo)
   - SUPABASE_KEY (usar "anon public", NO "service_role")
3. Guarda en un lugar seguro
```

👉 **Ver detalles en:** `SETUP_SUPABASE.md` (PASO 3)

---

### PASO 4: Configurar Streamlit Cloud ⚙️
**Tiempo: 2 minutos**

```
1. Ve a https://share.streamlit.io
2. Busca: "fichajes-simple"
3. Click en los 3 puntos (…) → Settings
4. Click: "Secrets"
5. Pega esto (reemplaza los valores):

[toml]
SUPABASE_URL = "https://tu-proyecto.supabase.co"
SUPABASE_KEY = "tu-clave-anon-aqui"
[/toml]

6. Click: "Save"
```

👉 **Ver detalles en:** `SETUP_SUPABASE.md` (PASO 5)

---

### PASO 5: Actualizar GitHub ✅
**Tiempo: 3 minutos**

```
1. Ve a GitHub: tu-usuario/fichajes-simple

2. Actualizar archivo "requirements.txt":
   - Click ✏️
   - Ctrl+A (borra todo)
   - Pega contenido de: requirements_supabase.txt
   - Commit: "Actualizar a Supabase"

3. Actualizar archivo "app.py":
   - Click ✏️
   - Ctrl+A (borra todo)
   - Pega contenido de: app_v5_supabase.py
   - Commit: "Migrar a Supabase v5"
```

👉 **Archivos:** `requirements_supabase.txt`, `app_v5_supabase.py`

---

### PASO 6: Verificar Deploy ✅
**Tiempo: 3-5 minutos**

```
1. Streamlit redeploy automático
2. Espera a que termine (ves "App running" en verde)
3. Prueba en: https://fichajes-simple.streamlit.app

Test:
   - Login: admin / admin123
   - Registra una jornada manual
   - Vuelve a Supabase → Table Editor
   - La tabla "jornadas" debe tener datos nuevos ✅
```

---

### PASO 7: Generar Datos de Prueba 🧪
**Tiempo: 5 minutos**

Ya con la app en Supabase:

```
1. Descarga: datos_prueba_noviembre.py

2. Edita el archivo:
   - Reemplaza SUPABASE_URL (tu URL real)
   - Reemplaza SUPABASE_KEY (tu clave anon real)

3. Instala Supabase localmente (si no lo tienes):
   pip install supabase

4. Ejecuta en terminal:
   python datos_prueba_noviembre.py

5. Aparecerá: "🚀 Generador de Datos..."
   Pulsa ENTER

6. Verifica:
   - Supabase → Table Editor → jornadas
   - Debes ver ~63 jornadas nuevas
   - 3 usuarios: Ray, Dulce, Juan
   - Período: Noviembre 2026
```

👉 **Archivo:** `datos_prueba_noviembre.py`

---

## 🎯 Resumen de Archivos

| Archivo | Propósito | Acción |
|---------|-----------|--------|
| `SETUP_SUPABASE.md` | Guía completa setup | 📖 Leer primero |
| `app_v5_supabase.py` | App con Supabase | ➡️ GitHub (como app.py) |
| `requirements_supabase.txt` | Dependencias Python | ➡️ GitHub (como requirements.txt) |
| `datos_prueba_noviembre.py` | Datos de prueba | 💾 Local (python) |

---

## ✅ Verifica que Todo Funciona

```
1. ✅ Cuenta Supabase creada
2. ✅ Tablas creadas (SQL ejecutado)
3. ✅ Claves obtenidas (URL + KEY)
4. ✅ secrets.toml en Streamlit completado
5. ✅ GitHub actualizado (app.py + requirements.txt)
6. ✅ Deploy completado (3-5 min)
7. ✅ Login funciona (admin/admin123)
8. ✅ Jornadas guardan en Supabase
9. ✅ Datos de prueba insertados
10. ✅ Admin ve todos los registros
```

---

## 🆘 Problemas Comunes

### ❌ "Invalid API Key"
```
→ Verifica que SUPABASE_KEY es "anon public"
→ No uses la clave "service_role"
→ La clave no debe tener espacios
```

### ❌ "Connection refused"
```
→ SUPABASE_URL debe empezar con https://
→ Verifica que el proyecto esté creado
→ Espera a que el proyecto termine de crearse
```

### ❌ "Table does not exist"
```
→ Vuelve a Supabase → SQL Editor
→ Ejecuta el SQL de SETUP_SUPABASE.md (PASO 4)
→ Verifica en Table Editor que las tablas estén ahí
```

### ❌ "Data not saving"
```
→ Verifica secrets.toml en Streamlit Cloud
→ Recarga la app (F5)
→ Revisa que app.py sea app_v5_supabase.py
→ Mira la consola de Streamlit (arriba a la derecha)
```

---

## 📞 Ayuda

Si algo no funciona:

1. ✅ Lee SETUP_SUPABASE.md
2. ✅ Verifica cada "PASO" arriba
3. ✅ Busca el error en "Problemas Comunes"
4. ✅ Avísame con screenshot del error

---

## 🎉 Una Vez Todo Funcione

La app tendrá:

✅ **Datos persistentes** en Supabase (no se pierden)
✅ **Admin panel** para ver todos los usuarios
✅ **Control semanal** (40h/semana)
✅ **Cronómetro** + Registro manual
✅ **Histórico** completo
✅ **Ubicaciones** variadas
✅ **Exportación Excel** (próximo paso)

---

**¡Avísame cuando tengas las claves de Supabase!** 🚀
