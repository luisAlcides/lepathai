# 🚀 Roadmap de Matemáticas para Ciencia de Datos e IA

Una aplicación de escritorio completa con base de datos SQLite local para gestionar tu progreso en el aprendizaje de matemáticas aplicadas a la ciencia de datos e inteligencia artificial.

## ✨ Características

- **📊 Base de datos SQLite local** - Almacena tu progreso de forma persistente
- **🎯 Seguimiento de progreso** - Marca temas completados y agrega notas
- **📈 Estadísticas de estudio** - Registra tiempo de estudio y dificultad
- **🔍 Filtros avanzados** - Busca por nivel, área o palabra clave
- **📤 Exportación de datos** - Exporta tu progreso a CSV o JSON
- **🌐 Interfaz web moderna** - Diseño responsive con TailwindCSS
- **💾 Persistencia local** - No necesitas conexión a internet para usar la app

## 🛠️ Requisitos del Sistema

- **Windows 10/11** (64-bit)
- **Python 3.8 o superior**
- **4GB RAM mínimo** (recomendado 8GB)
- **500MB espacio en disco**

## 📦 Instalación

### Opción 1: Ejecutable Pre-compilado (Recomendado)

1. Descarga la última versión desde [Releases](../../releases)
2. Extrae el archivo ZIP
3. Ejecuta `RoadmapMatematicasDSIA.exe`

### Opción 2: Compilar desde Código Fuente

#### Paso 1: Clonar el Repositorio
```bash
git clone https://github.com/tu-usuario/lepathai.git
cd lepathai
```

#### Paso 2: Instalar Dependencias
```bash
pip install -r requirements.txt
```

#### Paso 3: Ejecutar la Aplicación
```bash
python app.py
```

#### Paso 4: Crear Ejecutable (Opcional)
```bash
# Usar el script automático (Windows)
build_executable.bat

# O manualmente
pip install pyinstaller
pyinstaller roadmap_app.spec --clean
```

## 🚀 Uso de la Aplicación

### Inicio Rápido
1. **Ejecuta la aplicación** - Se abrirá automáticamente en tu navegador
2. **Explora los temas** - Navega por los 30 niveles de matemáticas
3. **Marca tu progreso** - Haz clic en los checkboxes para marcar temas completados
4. **Agrega notas** - Personaliza tu experiencia de aprendizaje

### Funcionalidades Principales

#### 📊 Dashboard de Progreso
- **Progreso general** - Porcentaje de temas completados
- **Progreso por nivel** - Avance en cada nivel de dificultad
- **Progreso por área** - Distribución por categorías matemáticas
- **Tiempo de estudio** - Total de horas invertidas

#### 🔍 Filtros y Búsqueda
- **Búsqueda por texto** - Encuentra temas específicos
- **Filtro por área** - Álgebra Lineal, Cálculo, Probabilidad, etc.
- **Filtro por nivel** - Del Nivel 1 (básico) al Nivel 30 (avanzado)

#### 📤 Exportación de Datos
- **CSV** - Para análisis en Excel o Google Sheets
- **JSON** - Para integración con otras aplicaciones

## 🗄️ Estructura de la Base de Datos

### Tabla `topics`
- **id** - Identificador único del tema
- **level** - Nivel de dificultad (1-30)
- **area** - Área matemática
- **topic** - Nombre del tema
- **example** - Ejemplo aplicado
- **resources** - Recursos de aprendizaje (JSON)

### Tabla `user_progress`
- **id** - Identificador único del progreso
- **topic_id** - Referencia al tema
- **completed** - Estado de completado
- **completed_at** - Fecha de completado
- **notes** - Notas personales del usuario

### Tabla `study_stats`
- **id** - Identificador único de estadísticas
- **topic_id** - Referencia al tema
- **study_time** - Tiempo de estudio en minutos
- **difficulty_rating** - Calificación de dificultad (1-5)
- **last_studied** - Última vez estudiado

## 🏗️ Arquitectura Técnica

```
lepathai/
├── app.py                 # Backend Flask principal
├── templates/             # Plantillas HTML
│   └── index.html        # Interfaz principal
├── roadmap.db            # Base de datos SQLite (se crea automáticamente)
├── requirements.txt      # Dependencias de Python
├── roadmap_app.spec     # Configuración de PyInstaller
├── build_executable.bat # Script de construcción (Windows)
├── build_executable.ps1 # Script de construcción (PowerShell)
└── README.md            # Este archivo
```

### Tecnologías Utilizadas
- **Backend**: Python + Flask
- **Base de Datos**: SQLite3
- **Frontend**: HTML + JavaScript + TailwindCSS
- **Empaquetado**: PyInstaller
- **Interfaz**: Aplicación web local

## 🔧 Desarrollo

### Ejecutar en Modo Desarrollo
```bash
# Activar entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar con debug
set FLASK_ENV=development  # Windows
export FLASK_ENV=development  # Linux/Mac
python app.py
```

### Estructura del Código
- **`app.py`** - Lógica principal de la aplicación Flask
- **`init_database()`** - Inicialización de la base de datos
- **`populate_database()`** - Poblado inicial con datos del roadmap
- **APIs REST** - Endpoints para CRUD de temas y progreso
- **Templates** - Interfaz de usuario HTML

## 📝 Personalización

### Agregar Nuevos Temas
Edita la función `populate_database()` en `app.py`:

```python
roadmap_data = [
    (nivel, 'Área', 'Tema', 'Ejemplo', recursos_json),
    # ... más temas
]
```

### Modificar Estilos
Edita `templates/index.html` para cambiar la apariencia de la interfaz.

### Agregar Nuevas Funcionalidades
Extiende `app.py` con nuevas rutas y funcionalidades según tus necesidades.

## 🐛 Solución de Problemas

### Error: "Python no está en el PATH"
1. Reinstala Python marcando "Add Python to PATH"
2. Reinicia la terminal/CMD
3. Verifica con `python --version`

### Error: "No se pueden instalar dependencias"
1. Actualiza pip: `python -m pip install --upgrade pip`
2. Verifica conexión a internet
3. Intenta con `pip install --user -r requirements.txt`

### Error: "No se puede crear el ejecutable"
1. Verifica que PyInstaller esté instalado: `pip show pyinstaller`
2. Asegúrate de tener permisos de escritura en el directorio
3. Ejecuta como administrador si es necesario

### La aplicación no se abre en el navegador
1. Verifica que el puerto 5000 esté libre
2. Abre manualmente: `http://127.0.0.1:5000`
3. Revisa la consola para mensajes de error

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 🙏 Agradecimientos

- **TailwindCSS** por el framework de estilos
- **Flask** por el framework web de Python
- **SQLite** por la base de datos ligera y eficiente
- **PyInstaller** por la herramienta de empaquetado

## 📞 Soporte

Si tienes problemas o preguntas:

1. **Issues de GitHub** - Reporta bugs o solicita features
2. **Discussions** - Pregunta y comparte con la comunidad
3. **Wiki** - Documentación adicional y tutoriales

---

**¡Que disfrutes tu viaje por las matemáticas de la ciencia de datos e IA! 🚀📚🧮**
