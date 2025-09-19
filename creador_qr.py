#!/usr/bin/env python3
"""
Creador de Códigos QR Permanentes
=================================
Este script genera códigos QR a partir de enlaces.
Los códigos QR no caducan por sí mismos - son permanentes mientras el enlace sea válido.

Autor: Script generado para Jerry
Fecha: 19 de septiembre de 2025
"""

import qrcode
import os
import sys
from datetime import datetime
from urllib.parse import urlparse

class CreadorQR:
    def __init__(self, directorio_salida="qr_generados"):
        """
        Inicializa el creador de QR
        
        Args:
            directorio_salida (str): Directorio donde se guardarán los QR generados
        """
        self.directorio_salida = directorio_salida
        self.crear_directorio_salida()
    
    def crear_directorio_salida(self):
        """Crea el directorio de salida si no existe"""
        if not os.path.exists(self.directorio_salida):
            os.makedirs(self.directorio_salida)
            print(f"✓ Directorio creado: {self.directorio_salida}")
    
    def validar_url(self, url):
        """
        Valida si la URL tiene un formato correcto
        
        Args:
            url (str): URL a validar
            
        Returns:
            bool: True si es válida, False si no
        """
        try:
            resultado = urlparse(url)
            return all([resultado.scheme, resultado.netloc])
        except:
            return False
    
    def generar_nombre_archivo(self, url):
        """
        Genera un nombre de archivo único basado en la URL y timestamp
        
        Args:
            url (str): URL del QR
            
        Returns:
            str: Nombre del archivo
        """
        # Obtener dominio de la URL para el nombre
        try:
            dominio = urlparse(url).netloc
            # Limpiar caracteres no válidos para nombres de archivo
            dominio = "".join(c for c in dominio if c.isalnum() or c in "._-")
        except:
            dominio = "qr"
        
        # Agregar timestamp para unicidad
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"QR_{dominio}_{timestamp}.png"
    
    def crear_qr(self, url, nombre_archivo=None, tamaño_caja=10, borde=4):
        """
        Crea un código QR para la URL especificada
        
        Args:
            url (str): URL para generar el QR
            nombre_archivo (str, optional): Nombre personalizado del archivo
            tamaño_caja (int): Tamaño de cada "caja" del QR (default: 10)
            borde (int): Tamaño del borde (default: 4)
            
        Returns:
            str: Ruta del archivo generado o None si hubo error
        """
        # Validar URL
        if not self.validar_url(url):
            print(f"❌ Error: URL no válida - {url}")
            return None
        
        try:
            # Configurar el QR con alta corrección de errores para mayor durabilidad
            qr = qrcode.QRCode(
                version=1,  # Controla el tamaño del QR (1 es el más pequeño)
                error_correction=qrcode.constants.ERROR_CORRECT_H,  # Máxima corrección de errores
                box_size=tamaño_caja,  # Tamaño de cada "caja"
                border=borde,  # Tamaño del borde
            )
            
            # Agregar datos al QR
            qr.add_data(url)
            qr.make(fit=True)
            
            # Crear imagen del QR en blanco y negro para máxima compatibilidad
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Generar nombre de archivo si no se especificó
            if nombre_archivo is None:
                nombre_archivo = self.generar_nombre_archivo(url)
            
            # Asegurar que tenga extensión .png
            if not nombre_archivo.lower().endswith('.png'):
                nombre_archivo += '.png'
            
            # Ruta completa del archivo
            ruta_archivo = os.path.join(self.directorio_salida, nombre_archivo)
            
            # Guardar imagen
            img.save(ruta_archivo)
            
            print(f"✓ QR generado exitosamente: {ruta_archivo}")
            print(f"  URL: {url}")
            print(f"  Tamaño: {img.size[0]}x{img.size[1]} píxeles")
            
            return ruta_archivo
            
        except Exception as e:
            print(f"❌ Error al generar QR: {str(e)}")
            return None
    
    def crear_multiples_qr(self, urls):
        """
        Crea múltiples códigos QR de una lista de URLs
        
        Args:
            urls (list): Lista de URLs
            
        Returns:
            list: Lista de rutas de archivos generados
        """
        archivos_generados = []
        total = len(urls)
        
        print(f"🚀 Generando {total} códigos QR...")
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{total}] Procesando: {url}")
            archivo = self.crear_qr(url)
            if archivo:
                archivos_generados.append(archivo)
        
        print(f"\n✅ Proceso completado. {len(archivos_generados)}/{total} QR generados exitosamente.")
        return archivos_generados


def mostrar_ayuda():
    """Muestra la ayuda del programa"""
    ayuda = """
🔗 CREADOR DE CÓDIGOS QR PERMANENTES 🔗

USO:
    python creador_qr.py <URL>                    # Generar un QR
    python creador_qr.py <URL1> <URL2> <URL3>    # Generar múltiples QR
    python creador_qr.py --ayuda                  # Mostrar esta ayuda

EJEMPLOS:
    python creador_qr.py https://www.google.com
    python creador_qr.py https://github.com https://stackoverflow.com
    
CARACTERÍSTICAS:
• Los códigos QR generados NO CADUCAN
• Alta corrección de errores para mayor durabilidad
• Formato PNG de alta calidad
• Nombres de archivo únicos con timestamp
• Validación automática de URLs

UBICACIÓN:
• Los QR se guardan en la carpeta 'qr_generados'
• Se crean automáticamente si no existe

NOTAS IMPORTANTES:
• Los QR no caducan, pero los enlaces sí pueden caducar
• Usa enlaces permanentes para máxima durabilidad
• El QR funcionará mientras el enlace sea válido
"""
    print(ayuda)


def main():
    """Función principal del programa"""
    # Verificar argumentos
    if len(sys.argv) < 2 or '--ayuda' in sys.argv or '-h' in sys.argv:
        mostrar_ayuda()
        return
    
    # Obtener URLs de los argumentos
    urls = sys.argv[1:]
    
    # Crear instancia del generador
    creador = CreadorQR()
    
    print("=" * 50)
    print("🔗 CREADOR DE CÓDIGOS QR PERMANENTES")
    print("=" * 50)
    
    if len(urls) == 1:
        # Generar un solo QR
        creador.crear_qr(urls[0])
    else:
        # Generar múltiples QR
        creador.crear_multiples_qr(urls)
    
    print("\n" + "=" * 50)
    print("💡 RECUERDA: Los QR no caducan, pero los enlaces sí pueden hacerlo.")
    print("   Usa enlaces permanentes para máxima durabilidad.")
    print("=" * 50)


if __name__ == "__main__":
    main()