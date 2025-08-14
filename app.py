import sqlite3
import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_from_directory
import webbrowser
import threading
import time

app = Flask(__name__)

# Configuración de la base de datos
DB_PATH = 'roadmap.db'

def init_database():
    """Inicializa la base de datos SQLite con las tablas necesarias"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Tabla para los temas del roadmap
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            level INTEGER NOT NULL,
            area TEXT NOT NULL,
            topic TEXT NOT NULL UNIQUE,
            example TEXT NOT NULL,
            resources TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabla para el progreso del usuario
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER NOT NULL,
            completed BOOLEAN DEFAULT FALSE,
            completed_at TIMESTAMP,
            notes TEXT,
            FOREIGN KEY (topic_id) REFERENCES topics (id)
        )
    ''')
    
    # Tabla para estadísticas de estudio
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS study_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER NOT NULL,
            study_time INTEGER DEFAULT 0,
            difficulty_rating INTEGER,
            last_studied TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (topic_id) REFERENCES topics (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def populate_database():
    """Puebla la base de datos con los datos del roadmap"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verificar si ya hay datos
    cursor.execute('SELECT COUNT(*) FROM topics')
    if cursor.fetchone()[0] > 0:
        conn.close()
        return
    
    # Datos del roadmap (versión simplificada para la demo)
    roadmap_data = [
        (1, 'Álgebra Lineal', 'Vectores: definición, operaciones básicas y propiedades', 
         'Representación de características en datasets, normalización de vectores',
         json.dumps([{'name': '3Blue1Brown: Vectores', 'url': 'https://www.youtube.com/watch?v=fNk_zzaMoSs'}])),
        (1, 'Álgebra Lineal', 'Producto punto y producto cruz, ortogonalidad',
         'Cálculo de similitud entre documentos, proyecciones ortogonales',
         json.dumps([{'name': 'MIT OCW: Gilbert Strang', 'url': 'https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/'}])),
        (2, 'Cálculo', 'Derivadas parciales y derivadas direccionales',
         'Gradientes en optimización, análisis de sensibilidad',
         json.dumps([{'name': 'Stewart: Multivariable Calculus', 'url': 'https://www.cengage.com/c/stewart-multivariable-calculus-8e-stewart/'}])),
        (2, 'Probabilidad', 'Variables aleatorias: discretas, continuas y mixtas',
         'Modelado de fenómenos aleatorios, simulación estocástica',
         json.dumps([{'name': 'Introduction to Probability Models', 'url': 'https://www.elsevier.com/books/introduction-to-probability-models/ross/978-0-12-814346-9'}])),
        (3, 'Estadística', 'Estimación de parámetros: métodos de momentos y máxima verosimilitud',
         'Ajuste de modelos, inferencia estadística',
         json.dumps([{'name': 'Mathematical Statistics', 'url': 'https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly/'}])),
        (3, 'ML Matemático', 'Optimización convexa: teoría y algoritmos',
         'SVM, regularización, programación lineal',
         json.dumps([{'name': 'Convex Optimization', 'url': 'https://web.stanford.edu/~boyd/cvxbook/'}])),
        (4, 'IA Avanzada', 'Álgebra tensorial y cálculo tensorial',
         'Redes neuronales convolucionales, procesamiento de imágenes',
         json.dumps([{'name': 'Tensor Calculus', 'url': 'https://www.cambridge.org/core/books/tensor-calculus/'}])),
        (4, 'Python DS', 'NumPy: Arrays, broadcasting y operaciones vectorizadas',
         'Manipulación de datos numéricos, operaciones matriciales eficientes',
         json.dumps([{'name': 'NumPy Documentation', 'url': 'https://numpy.org/doc/'}])),
        (5, 'Python ML', 'Scikit-learn: Algoritmos de ML clásicos',
         'Clasificación, regresión, clustering, validación cruzada',
         json.dumps([{'name': 'Scikit-learn User Guide', 'url': 'https://scikit-learn.org/stable/user_guide.html'}])),
    ]
    
    cursor.executemany('''
        INSERT INTO topics (level, area, topic, example, resources)
        VALUES (?, ?, ?, ?, ?)
    ''', roadmap_data)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Página principal de la aplicación"""
    return render_template('index.html')

@app.route('/api/topics')
def get_topics():
    """API para obtener todos los temas"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT t.*, 
               COALESCE(up.completed, FALSE) as completed,
               up.notes,
               COALESCE(ss.study_time, 0) as study_time,
               COALESCE(ss.difficulty_rating, 0) as difficulty_rating
        FROM topics t
        LEFT JOIN user_progress up ON t.id = up.topic_id
        LEFT JOIN study_stats ss ON t.id = ss.topic_id
        ORDER BY t.level, t.area, t.topic
    ''')
    
    columns = [description[0] for description in cursor.description]
    topics = []
    
    for row in cursor.fetchall():
        topic_dict = dict(zip(columns, row))
        topic_dict['resources'] = json.loads(topic_dict['resources'])
        topics.append(topic_dict)
    
    conn.close()
    return jsonify(topics)

@app.route('/api/progress', methods=['POST'])
def update_progress():
    """API para actualizar el progreso del usuario"""
    data = request.json
    topic_id = data.get('topic_id')
    completed = data.get('completed')
    notes = data.get('notes', '')
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verificar si ya existe un registro de progreso
    cursor.execute('SELECT id FROM user_progress WHERE topic_id = ?', (topic_id,))
    existing = cursor.fetchone()
    
    if existing:
        # Actualizar registro existente
        cursor.execute('''
            UPDATE user_progress 
            SET completed = ?, notes = ?, completed_at = CASE WHEN ? THEN CURRENT_TIMESTAMP ELSE NULL END
            WHERE topic_id = ?
        ''', (completed, notes, completed, topic_id))
    else:
        # Crear nuevo registro
        cursor.execute('''
            INSERT INTO user_progress (topic_id, completed, notes, completed_at)
            VALUES (?, ?, ?, CASE WHEN ? THEN CURRENT_TIMESTAMP ELSE NULL END)
        ''', (topic_id, completed, notes, completed))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/stats', methods=['POST'])
def update_stats():
    """API para actualizar estadísticas de estudio"""
    data = request.json
    topic_id = data.get('topic_id')
    study_time = data.get('study_time', 0)
    difficulty_rating = data.get('difficulty_rating')
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verificar si ya existe un registro de estadísticas
    cursor.execute('SELECT id FROM study_stats WHERE topic_id = ?', (topic_id,))
    existing = cursor.fetchone()
    
    if existing:
        # Actualizar registro existente
        cursor.execute('''
            UPDATE study_stats 
            SET study_time = study_time + ?, 
                difficulty_rating = COALESCE(?, difficulty_rating),
                last_studied = CURRENT_TIMESTAMP
            WHERE topic_id = ?
        ''', (study_time, difficulty_rating, topic_id))
    else:
        # Crear nuevo registro
        cursor.execute('''
            INSERT INTO study_stats (topic_id, study_time, difficulty_rating, last_studied)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ''', (topic_id, study_time, difficulty_rating))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/export/csv')
def export_csv():
    """Exportar datos a CSV"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT t.level, t.area, t.topic, t.example, t.resources,
               COALESCE(up.completed, FALSE) as completed,
               up.notes
        FROM topics t
        LEFT JOIN user_progress up ON t.id = up.topic_id
        ORDER BY t.level, t.area, t.topic
    ''')
    
    rows = cursor.fetchall()
    conn.close()
    
    csv_content = "Nivel,Área,Tema,Ejemplo,Recursos,Completado,Notas\n"
    
    for row in rows:
        level, area, topic, example, resources, completed, notes = row
        resources_list = json.loads(resources)
        resources_str = "; ".join([f"{r['name']}: {r['url']}" for r in resources_list])
        
        csv_content += f'"{level}","{area}","{topic}","{example}","{resources_str}","{completed}","{notes or ""}"\n'
    
    response = app.response_class(
        response=csv_content,
        status=200,
        mimetype='text/csv'
    )
    response.headers['Content-Disposition'] = 'attachment; filename=roadmap_progress.csv'
    return response

@app.route('/api/export/json')
def export_json():
    """Exportar datos a JSON"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT t.*, 
               COALESCE(up.completed, FALSE) as completed,
               up.notes,
               COALESCE(ss.study_time, 0) as study_time,
               COALESCE(ss.difficulty_rating, 0) as difficulty_rating
        FROM topics t
        LEFT JOIN user_progress up ON t.id = up.topic_id
        LEFT JOIN study_stats ss ON t.id = ss.topic_id
        ORDER BY t.level, t.area, t.topic
    ''')
    
    columns = [description[0] for description in cursor.description]
    topics = []
    
    for row in cursor.fetchall():
        topic_dict = dict(zip(columns, row))
        topic_dict['resources'] = json.loads(topic_dict['resources'])
        topics.append(topic_dict)
    
    conn.close()
    
    response = app.response_class(
        response=json.dumps(topics, indent=2, ensure_ascii=False),
        status=200,
        mimetype='application/json'
    )
    response.headers['Content-Disposition'] = 'attachment; filename=roadmap_progress.json'
    return response

@app.route('/api/dashboard')
def get_dashboard():
    """Obtener estadísticas del dashboard"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Total de temas
    cursor.execute('SELECT COUNT(*) FROM topics')
    total_topics = cursor.fetchone()[0]
    
    # Temas completados
    cursor.execute('SELECT COUNT(*) FROM user_progress WHERE completed = TRUE')
    completed_topics = cursor.fetchone()[0]
    
    # Progreso por nivel
    cursor.execute('''
        SELECT t.level, COUNT(*) as total, 
               COUNT(CASE WHEN up.completed THEN 1 END) as completed
        FROM topics t
        LEFT JOIN user_progress up ON t.id = up.topic_id
        GROUP BY t.level
        ORDER BY t.level
    ''')
    progress_by_level = cursor.fetchall()
    
    # Áreas más estudiadas
    cursor.execute('''
        SELECT t.area, COUNT(*) as total,
               COUNT(CASE WHEN up.completed THEN 1 END) as completed
        FROM topics t
        LEFT JOIN user_progress up ON t.id = up.topic_id
        GROUP BY t.area
        ORDER BY completed DESC
    ''')
    progress_by_area = cursor.fetchall()
    
    # Tiempo total de estudio
    cursor.execute('SELECT COALESCE(SUM(study_time), 0) FROM study_stats')
    total_study_time = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_topics': total_topics,
        'completed_topics': completed_topics,
        'progress_percentage': round((completed_topics / total_topics * 100) if total_topics > 0 else 0, 1),
        'progress_by_level': [{'level': row[0], 'total': row[1], 'completed': row[2]} for row in progress_by_level],
        'progress_by_area': [{'area': row[0], 'total': row[1], 'completed': row[2]} for row in progress_by_area],
        'total_study_time': total_study_time
    })

def open_browser():
    """Abre el navegador después de un pequeño delay"""
    time.sleep(1.5)
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    # Inicializar base de datos
    init_database()
    populate_database()
    
    print("🚀 Iniciando Roadmap de Matemáticas para Ciencia de Datos e IA...")
    print("📊 Base de datos SQLite inicializada correctamente")
    print("🌐 Abriendo aplicación en el navegador...")
    
    # Abrir navegador en un hilo separado
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Iniciar aplicación Flask
    app.run(host='127.0.0.1', port=5000, debug=False)
