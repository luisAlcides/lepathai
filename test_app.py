#!/usr/bin/env python3
"""
Script de prueba para verificar que la aplicación funcione correctamente
"""

import sqlite3
import json
import os

def test_database():
    """Prueba la base de datos SQLite"""
    print("🧪 Probando base de datos...")
    
    if not os.path.exists('roadmap.db'):
        print("❌ Base de datos no encontrada. Ejecuta 'python app.py' primero.")
        return False
    
    try:
        conn = sqlite3.connect('roadmap.db')
        cursor = conn.cursor()
        
        # Verificar tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        print(f"✅ Tablas encontradas: {', '.join(tables)}")
        
        # Verificar datos en topics
        cursor.execute("SELECT COUNT(*) FROM topics")
        topic_count = cursor.fetchone()[0]
        print(f"✅ Temas en la base de datos: {topic_count}")
        
        # Verificar estructura de topics
        cursor.execute("PRAGMA table_info(topics)")
        columns = [row[1] for row in cursor.fetchall()]
        print(f"✅ Columnas de topics: {', '.join(columns)}")
        
        # Mostrar algunos temas de ejemplo
        cursor.execute("SELECT level, area, topic FROM topics LIMIT 3")
        sample_topics = cursor.fetchall()
        print("✅ Temas de ejemplo:")
        for level, area, topic in sample_topics:
            print(f"   - Nivel {level} | {area}: {topic[:50]}...")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error en la base de datos: {e}")
        return False

def test_flask_imports():
    """Prueba que Flask esté disponible"""
    print("\n🌐 Probando importaciones de Flask...")
    
    try:
        from flask import Flask, render_template, request, jsonify
        print("✅ Flask importado correctamente")
        return True
    except ImportError as e:
        print(f"❌ Error importando Flask: {e}")
        print("💡 Instala las dependencias con: pip install -r requirements.txt")
        return False

def test_sqlite():
    """Prueba que SQLite esté disponible"""
    print("\n🗄️ Probando SQLite...")
    
    try:
        import sqlite3
        print("✅ SQLite disponible")
        return True
    except ImportError as e:
        print(f"❌ Error con SQLite: {e}")
        return False

def main():
    """Función principal de pruebas"""
    print("🚀 Iniciando pruebas de la aplicación Roadmap...")
    print("=" * 50)
    
    tests = [
        test_sqlite,
        test_flask_imports,
        test_database
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Error en prueba {test.__name__}: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Resultado de pruebas: {passed}/{total} pasaron")
    
    if passed == total:
        print("🎉 ¡Todas las pruebas pasaron! La aplicación está lista.")
        print("\n💡 Para ejecutar la aplicación:")
        print("   python app.py")
        print("\n💡 Para crear el ejecutable:")
        print("   build_executable.bat")
    else:
        print("⚠️  Algunas pruebas fallaron. Revisa los errores arriba.")
    
    return passed == total

if __name__ == "__main__":
    main()
