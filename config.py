"""
Archivo de configuración para la aplicación Roadmap de Matemáticas DS IA
"""

import os
from pathlib import Path

# Configuración de la aplicación
class Config:
    # Configuración básica
    APP_NAME = "Roadmap Matemáticas DS IA"
    APP_VERSION = "1.0.0"
    APP_DESCRIPTION = "Aplicación de escritorio para gestionar progreso en matemáticas de ciencia de datos e IA"
    
    # Configuración de la base de datos
    DB_NAME = "roadmap.db"
    DB_PATH = Path(__file__).parent / DB_NAME
    
    # Configuración del servidor Flask
    HOST = "127.0.0.1"
    PORT = 5000
    DEBUG = False
    
    # Configuración de la interfaz
    AUTO_OPEN_BROWSER = True
    BROWSER_DELAY = 1.5  # segundos
    
    # Configuración de exportación
    EXPORT_CSV_FILENAME = "roadmap_progress.csv"
    EXPORT_JSON_FILENAME = "roadmap_progress.json"
    
    # Configuración de PyInstaller
    EXECUTABLE_NAME = "RoadmapMatematicasDSIA"
    
    # Configuración de logging
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Configuración de seguridad
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Configuración de la base de datos
    DATABASE_CONFIG = {
        'sqlite': {
            'database': str(DB_PATH),
            'check_same_thread': False,
            'timeout': 20.0
        }
    }
    
    # Configuración de temas del roadmap
    ROADMAP_LEVELS = 30
    ROADMAP_AREAS = [
        'Álgebra Lineal',
        'Cálculo', 
        'Probabilidad',
        'Estadística',
        'Estadística Avanzada',
        'ML Matemático',
        'IA Avanzada',
        'Matemáticas Especializadas',
        'Investigación',
        'Estadística Aplicada',
        'ML Avanzado',
        'Deep Learning',
        'NLP Avanzado',
        'Computer Vision',
        'Big Data',
        'MLOps',
        'IA de Vanguardia',
        'Python DS',
        'Python ML',
        'Python DL',
        'Python NLP',
        'Python CV',
        'Python BigData',
        'Python MLOps',
        'Python Research',
        'Python AI Frontier',
        'Python Production'
    ]
    
    # Configuración de recursos por defecto
    DEFAULT_RESOURCES = [
        {
            'name': 'Documentación Oficial',
            'url': 'https://docs.python.org/',
            'type': 'documentation'
        },
        {
            'name': 'Tutorial Interactivo',
            'url': 'https://www.learnpython.org/',
            'type': 'tutorial'
        }
    ]

# Configuración de desarrollo
class DevelopmentConfig(Config):
    DEBUG = True
    LOG_LEVEL = "DEBUG"
    AUTO_OPEN_BROWSER = True

# Configuración de producción
class ProductionConfig(Config):
    DEBUG = False
    LOG_LEVEL = "WARNING"
    AUTO_OPEN_BROWSER = False
    SECRET_KEY = os.environ.get('SECRET_KEY')

# Configuración de testing
class TestingConfig(Config):
    TESTING = True
    DEBUG = True
    DB_NAME = "test_roadmap.db"
    DB_PATH = Path(__file__).parent / DB_NAME

# Diccionario de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(config_name=None):
    """Obtiene la configuración especificada o la configuración por defecto"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')
    
    return config.get(config_name, config['default'])

def init_app_config(app):
    """Inicializa la configuración de la aplicación Flask"""
    config_name = os.environ.get('FLASK_ENV', 'default')
    app.config.from_object(config[config_name])
    
    # Configuraciones adicionales específicas de Flask
    app.config['SECRET_KEY'] = get_config(config_name).SECRET_KEY
    app.config['DATABASE'] = get_config(config_name).DATABASE_CONFIG['sqlite']
    
    return app
