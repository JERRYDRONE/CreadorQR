#!/usr/bin/env python3
"""
Creador QR Interactivo
=====================
Versión interactiva del creador de códigos QR.
Te permite generar QR de forma fácil e interactiva.
"""

from creador_qr import CreadorQR

def main():
    """Función principal interactiva"""
    print("🔗 CREADOR DE CÓDIGOS QR INTERACTIVO")
    print("=" * 40)
    print("Los códigos QR generados NO CADUCAN")
    print("=" * 40)
    
    creador = CreadorQR()
    
    while True:
        print("\n¿Qué quieres hacer?")
        print("1. Generar un código QR")
        print("2. Generar múltiples códigos QR")
        print("3. Salir")
        
        opcion = input("\nElige una opción (1-3): ").strip()
        
        if opcion == "1":
            generar_qr_individual(creador)
        elif opcion == "2":
            generar_multiples_qr(creador)
        elif opcion == "3":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Intenta de nuevo.")

def generar_qr_individual(creador):
    """Genera un solo código QR"""
    print("\n--- GENERAR UN CÓDIGO QR ---")
    
    while True:
        url = input("Ingresa la URL (o 'volver' para regresar): ").strip()
        
        if url.lower() == 'volver':
            return
        
        if not url:
            print("❌ Por favor ingresa una URL.")
            continue
        
        # Agregar http:// si no tiene protocolo
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            print(f"🔧 URL ajustada a: {url}")
        
        # Preguntar por nombre personalizado
        nombre = input("Nombre del archivo (opcional, presiona Enter para auto-generar): ").strip()
        nombre = nombre if nombre else None
        
        # Generar QR
        archivo = creador.crear_qr(url, nombre)
        
        if archivo:
            print(f"\n✅ ¡QR creado exitosamente!")
            print(f"📁 Ubicación: {archivo}")
        
        break

def generar_multiples_qr(creador):
    """Genera múltiples códigos QR"""
    print("\n--- GENERAR MÚLTIPLES CÓDIGOS QR ---")
    print("Ingresa las URLs una por línea.")
    print("Cuando termines, escribe 'fin' y presiona Enter.")
    
    urls = []
    
    while True:
        url = input(f"URL #{len(urls) + 1} (o 'fin' para terminar): ").strip()
        
        if url.lower() == 'fin':
            break
        
        if not url:
            print("❌ URL vacía ignorada.")
            continue
        
        # Agregar http:// si no tiene protocolo
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            print(f"🔧 URL ajustada a: {url}")
        
        urls.append(url)
        print(f"✓ URL {len(urls)} agregada")
    
    if not urls:
        print("❌ No se ingresaron URLs.")
        return
    
    print(f"\n🚀 Generando {len(urls)} códigos QR...")
    archivos = creador.crear_multiples_qr(urls)
    
    if archivos:
        print(f"\n✅ ¡{len(archivos)} códigos QR creados exitosamente!")
        print("📁 Archivos generados:")
        for archivo in archivos:
            print(f"  • {archivo}")

if __name__ == "__main__":
    main()