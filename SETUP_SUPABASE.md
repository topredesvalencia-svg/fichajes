# 📊 SETUP SUPABASE - TopRedesValencia Jornada Laboral

## ✅ PASO 1: Crear Cuenta en Supabase

### 1.1 Ir a Supabase
```
https://supabase.com
Click: "Start your project"
```

### 1.2 Registrarse
```
Email: tu-email@gmail.com
Contraseña: fuerte
```

### 1.3 Verificar email
```
Revisa tu email y click en enlace de verificación
```

---

## ✅ PASO 2: Crear Proyecto

### 2.1 Dashboard
```
Una vez logeado, verás: "Create a new project"
Click: "New Project"
```

### 2.2 Configurar Proyecto
```
Project name: TopRedesValencia
Database password: contraseña_fuerte_123
Region: Closest to you (ej: "Europe - Frankfurt")
Pricing Plan: Free (suficiente para empezar)
Click: "Create new project"
```

### 2.3 Esperar
```
Supabase crea la BD (tarda 1-2 minutos)
Cuando esté listo, verás el dashboard
```

---

## ✅ PASO 3: Obtener Claves

### 3.1 Settings
```
Click: "Settings" (abajo a la izquierda)
→ "API"
```

### 3.2 Copiar Claves
```
SUPABASE_URL = (URL en "Project URL")
SUPABASE_KEY = (clave en "anon public")

Copia ambas
```

---

## ✅ PASO 4: Crear Tablas

### 4.1 SQL Editor
```
Click: "SQL Editor" (en menú izquierdo)
```

### 4.2 Ejecutar SQL

Copia y pega este SQL, luego click "Run":

```sql
-- Tabla Usuarios
CREATE TABLE usuarios (
  id SERIAL PRIMARY KEY,
  usuario TEXT UNIQUE NOT NULL,
  contraseña TEXT NOT NULL,
  activo BOOLEAN DEFAULT true,
  fecha_registro DATE DEFAULT CURRENT_DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Jornadas
CREATE TABLE jornadas (
  id SERIAL PRIMARY KEY,
  usuario TEXT NOT NULL REFERENCES usuarios(usuario),
  fecha DATE NOT NULL,
  entrada TIME NOT NULL,
  salida TIME NOT NULL,
  horas DECIMAL(5,2) NOT NULL,
  ubicacion TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear índices para búsquedas rápidas
CREATE INDEX idx_jornadas_usuario ON jornadas(usuario);
CREATE INDEX idx_jornadas_fecha ON jornadas(fecha);

-- Usuario admin por defecto
INSERT INTO usuarios (usuario, contraseña, activo, fecha_registro) 
VALUES ('admin', 'admin123', true, '2024-01-01');
```

### 4.3 Verificar
```
Click: "Table Editor" (en menú izquierdo)
Verás dos tablas: "usuarios" y "jornadas"
```

---

## ✅ PASO 5: Configurar Streamlit Cloud

### 5.1 Ir a Streamlit Cloud
```
https://share.streamlit.io
```

### 5.2 Ir a tu app
```
Busca: fichajes-simple
Click: en los 3 puntos (...)
Click: "Settings"
```

### 5.3 Secrets
```
Click: "Secrets"
Pega esto:
```

```toml
SUPABASE_URL = "tu-url-aqui"
SUPABASE_KEY = "tu-key-aqui"
```

Reemplaza con tus valores reales

### 5.4 Save
```
Click: "Save"
```

---

## ✅ PASO 6: Actualizar requirements.txt

Agrega a `requirements.txt`:

```
streamlit>=1.32.0
pandas>=2.2.0
openpyxl>=3.1.0
supabase>=2.0.0
python-dotenv>=1.0.0
```

---

## ✅ PASO 7: Subir a GitHub

### 7.1 Descargar
```
app_v5_supabase.py
requirements_supabase.txt
```

### 7.2 GitHub
```
Repo: fichajes-simple

app.py:
1. Click ✏️
2. Ctrl+A (borra)
3. Pega contenido de app_v5_supabase.py
4. Commit: "Migrar a Supabase v5"

requirements.txt:
1. Click ✏️
2. Ctrl+A (borra)
3. Pega contenido de requirements_supabase.txt
4. Commit: "Actualizar a Supabase"
```

---

## ✅ PASO 8: Esperar Deploy

```
Streamlit redeploy automático (2-3 min)
Luego prueba: https://fichajes-simple.streamlit.app
```

---

## 🧪 Verificar Funciona

```
1. Login: admin / admin123
2. Crear usuario: juan / 1234
3. Registrar jornada
4. Volver a Supabase Dashboard
5. Tabla "jornadas" debe tener datos
```

---

## 📋 Checklist

- ✅ Cuenta Supabase creada
- ✅ Proyecto creado
- ✅ Claves copiadas (URL + KEY)
- ✅ Tablas creadas (SQL ejecutado)
- ✅ secrets.toml en Streamlit actualizado
- ✅ requirements.txt actualizado
- ✅ app.py actualizado
- ✅ GitHub commits realizados
- ✅ Deploy completado
- ✅ Datos guardándose en Supabase

---

## 🆘 Errores Comunes

### "Invalid API Key"
```
→ Verificar que SUPABASE_KEY es el "anon public"
→ No usar la "service_role" key
```

### "Connection refused"
```
→ Verificar que SUPABASE_URL es completo (con https://)
→ Verificar que el proyecto esté creado en Supabase
```

### "Table does not exist"
```
→ Verificar que el SQL fue ejecutado correctamente
→ Ir a "Table Editor" y verificar que existen las tablas
```

---

## 💾 Ventajas de Supabase

✅ Base de datos real (PostgreSQL)
✅ Datos persisten siempre
✅ Escalable profesionalmente
✅ APIs automáticas
✅ Dashboard para ver datos
✅ Backups automáticos
✅ Gratis (plan generoso)
✅ Mejor que archivos locales

---

**Una vez tengas las claves, avísame y continuamos.** ✅
