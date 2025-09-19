# 🔗 Creador de Códigos QR Permanentes

Este proyecto te permite crear códigos QR que **NO CADUCAN** a partir de enlaces. Los códigos QR son permanentes por naturaleza - solo caducan si el enlace al que apuntan deja de funcionar.

## 🌟 Características

- ✅ **Códigos QR permanentes** - No tienen fecha de caducidad
- ✅ **Alta corrección de errores** - Funcionan incluso si se dañan parcialmente
- ✅ **Múltiples formatos de uso** - Línea de comandos e interactivo
- ✅ **Validación automática** - Verifica que las URLs sean válidas
- ✅ **Nombres únicos** - Cada QR tiene un nombre único con timestamp
- ✅ **Fácil de usar** - Interfaces simples y claras

## 🚀 Instalación

1. **Clona o descarga** este proyecto
2. **Instala las dependencias**:
   ```bash
   pip install qrcode[pil] pillow
   ```

## 📖 Cómo usar

### Método 1: Línea de comandos

```bash
# Generar un QR
python creador_qr.py https://www.ejemplo.com

# Generar múltiples QR
python creador_qr.py https://google.com https://github.com https://stackoverflow.com

# Ver ayuda
python creador_qr.py --ayuda
```

### Método 2: Modo interactivo

```bash
python qr_interactivo.py
```

El modo interactivo te guía paso a paso para crear tus códigos QR.

## 📁 Estructura del proyecto

```
CreadorQR/
├── creador_qr.py      # Script principal (línea de comandos)
├── qr_interactivo.py  # Versión interactiva
├── README.md          # Este archivo
└── qr_generados/      # Carpeta donde se guardan los QR (se crea automáticamente)
```

## 💡 Consejos importantes

### ¿Por qué no caducan los QR?

Los códigos QR son simplemente una representación visual de texto/datos. **No tienen fecha de caducidad incorporada**. Un QR funciona mientras:

1. ✅ El código físico esté legible
2. ✅ El enlace al que apunta siga funcionando

### Para máxima durabilidad:

- 🔗 **Usa enlaces permanentes** (evita acortadores temporales)
- 🌐 **Prefiere HTTPS** sobre HTTP
- 📊 **Usa dominios confiables** que no expiren
- 💾 **Haz backup de tus QR** importantes

### Ejemplos de enlaces duraderos:

✅ **BUENOS:**
- `https://tu-sitio-web.com/pagina-permanente`
- `https://github.com/usuario/proyecto`
- `https://wikipedia.org/wiki/Tema`

❌ **EVITAR:**
- Enlaces de bit.ly, tinyurl (pueden caducar)
- Enlaces con tokens temporales
- URLs de servicios gratuitos inestables

## 🛠️ Personalización

Puedes modificar los parámetros del QR editando `creador_qr.py`:

```python
# En la función crear_qr()
qr = qrcode.QRCode(
    version=1,                                    # Tamaño (1-40)
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Corrección de errores
    box_size=10,                                 # Tamaño de píxel
    border=4,                                    # Borde
)
```

### Niveles de corrección de errores:

- `ERROR_CORRECT_L` - ~7% (más pequeño)
- `ERROR_CORRECT_M` - ~15% (balance)
- `ERROR_CORRECT_Q` - ~25% (buena calidad)
- `ERROR_CORRECT_H` - ~30% (máxima durabilidad) ⭐ **Recomendado**

## 🎯 Casos de uso

- **Tarjetas de visita** - Enlaces a tu perfil profesional
- **Menús de restaurante** - Enlaces permanentes a tu carta
- **Información de contacto** - vCard o enlaces a WhatsApp
- **Redes sociales** - Enlaces directos a perfiles
- **Documentación** - Enlaces a manuales o guías
- **Eventos** - Información permanente del evento

## 🔧 Solución de problemas

### "ModuleNotFoundError: No module named 'qrcode'"
```bash
pip install qrcode[pil] pillow
```

### "URL no válida"
Asegúrate de incluir `http://` o `https://` al principio de la URL.

### Los QR son muy pequeños/grandes
Modifica el parámetro `box_size` en el código (valores típicos: 5-15).

## 📞 Soporte

Si tienes problemas:

1. Verifica que tengas Python 3.6 o superior
2. Asegúrate de haber instalado las dependencias
3. Verifica que las URLs sean válidas y accesibles

## 📄 Licencia

Este proyecto es de uso libre. Puedes modificarlo y distribuirlo como gustes.

---

**💡 Recuerda:** Los códigos QR no caducan, pero los enlaces sí pueden hacerlo. ¡Usa enlaces permanentes para máxima durabilidad!