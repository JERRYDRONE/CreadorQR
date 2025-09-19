#!/usr/bin/env python3
"""
Ejemplo de uso del Creador de QR
===============================
Este archivo demuestra cómo usar la clase CreadorQR directamente en tu código.
"""

from creador_qr import CreadorQR

def ejemplo_basico():
    """Ejemplo básico de uso"""
    print("🔗 EJEMPLO BÁSICO")
    print("-" * 30)
    
    # Crear instancia del generador
    creador = CreadorQR()
    
    # Generar un QR simple
    url = "https://www.google.com"
    archivo = creador.crear_qr(url)
    
    if archivo:
        print(f"✅ QR creado: {archivo}")
    else:
        print("❌ Error al crear QR")

def ejemplo_personalizado():
    """Ejemplo con personalización"""
    print("\n🎨 EJEMPLO PERSONALIZADO")
    print("-" * 30)
    
    # Crear instancia con directorio personalizado
    creador = CreadorQR(directorio_salida="mis_qr_especiales")
    
    # Generar QR con parámetros personalizados
    url = "https://github.com"
    archivo = creador.crear_qr(
        url=url,
        nombre_archivo="github_qr.png",
        tamaño_caja=15,  # QR más grande
        borde=2          # Borde más pequeño
    )
    
    if archivo:
        print(f"✅ QR personalizado creado: {archivo}")

def ejemplo_multiples():
    """Ejemplo con múltiples URLs"""
    print("\n📚 EJEMPLO MÚLTIPLES QR")
    print("-" * 30)
    
    creador = CreadorQR()
    
    # Lista de URLs para generar
    urls = [
        "https://www.python.org",
        "https://stackoverflow.com",
        "https://github.com",
        "https://www.wikipedia.org"
    ]
    
    # Generar todos los QR
    archivos = creador.crear_multiples_qr(urls)
    
    print(f"✅ Se generaron {len(archivos)} códigos QR")

def ejemplo_validacion():
    """Ejemplo de validación de URLs"""
    print("\n🔍 EJEMPLO VALIDACIÓN")
    print("-" * 30)
    
    creador = CreadorQR()
    
    # URLs de prueba (algunas válidas, otras no)
    urls_prueba = [
        "https://www.google.com",           # ✅ Válida
        "http://ejemplo.com",               # ✅ Válida
        "www.sitio-sin-protocolo.com",      # ❌ Sin protocolo
        "https://",                         # ❌ Incompleta
        "no-es-una-url",                    # ❌ No es URL
        "https://www.reddit.com"            # ✅ Válida
    ]
    
    for url in urls_prueba:
        print(f"Probando: {url}")
        es_valida = creador.validar_url(url)
        print(f"  ¿Válida? {'✅ Sí' if es_valida else '❌ No'}")
        
        if es_valida:
            archivo = creador.crear_qr(url)
            if archivo:
                print(f"  📁 Archivo: {archivo}")
        print()

if __name__ == "__main__":
    print("🚀 EJEMPLOS DE USO DEL CREADOR QR")
    print("=" * 50)
    
    # Ejecutar ejemplos
    ejemplo_basico()
    ejemplo_personalizado()
    ejemplo_multiples()
    ejemplo_validacion()
    
    print("\n" + "=" * 50)
    print("✅ ¡Todos los ejemplos completados!")
    print("💡 Revisa las carpetas generadas para ver los QR creados.")
    print("=" * 50)