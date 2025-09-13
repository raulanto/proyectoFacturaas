import shutil
import zipfile
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape


def generar_factura(datos, ruta_archivo):
    """
    Genera una factura en formato Word (.docx) reemplazando placeholders con datos.

    Args:
        datos (dict): Diccionario con los datos a reemplazar {placeholder: valor}
        ruta_archivo (str): Ruta donde guardar el archivo generado
    """
    try:
        # Crear copia temporal de la plantilla
        if os.path.exists('documento_tmp'):
            shutil.rmtree('documento_tmp')
        shutil.copytree('plantilla', 'documento_tmp')

        # Leer el documento XML
        document_path = 'document.xml'

        # Método 1: Escape de caracteres especiales
        with open(document_path, 'r', encoding='utf-8') as file:
            data = file.read()

            # Procesar cada placeholder
            for key, value in datos.items():
                # Escapar caracteres especiales XML
                value_escaped = escape_xml_content(str(value))
                data = data.replace(key, value_escaped)

        # Escribir el archivo modificado
        with open('documento_tmp/word/document.xml', 'w', encoding='utf-8', newline='') as file:
            file.write(data)

        # Crear el archivo ZIP (docx)
        crear_docx(ruta_archivo)

    except Exception as e:
        print(f"Error al generar factura: {e}")
        raise
    finally:
        # Limpiar archivos temporales
        if os.path.exists('documento_tmp'):
            shutil.rmtree('documento_tmp')


def escape_xml_content(text):
    """
    Escapa caracteres especiales para XML, manteniendo el formato de Word
    """
    # Caracteres que deben ser escapados en XML
    replacements = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&apos;'
    }

    result = str(text)
    for char, replacement in replacements.items():
        result = result.replace(char, replacement)

    return result


def crear_docx(ruta_archivo):
    """
    Crea el archivo .docx comprimiendo la carpeta temporal
    """
    with zipfile.ZipFile(ruta_archivo, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zipf:
        for root, dirs, files in os.walk('documento_tmp'):
            for file in files:
                file_path = os.path.join(root, file)
                arc_path = os.path.relpath(file_path, 'documento_tmp')
                zipf.write(file_path, arc_path)


# Alternativa usando ElementTree (más robusta para XML)
def generar_factura_xml_safe(datos, ruta_archivo):
    """
    Versión alternativa usando ElementTree para manejo más seguro de XML
    """
    try:
        if os.path.exists('documento_tmp'):
            shutil.rmtree('documento_tmp')
        shutil.copytree('plantilla', 'documento_tmp')

        document_path = 'documento_tmp/word/document.xml'

        # Parsear XML usando ElementTree
        tree = ET.parse(document_path)
        root = tree.getroot()

        # Convertir a string para procesamiento
        xml_string = ET.tostring(root, encoding='unicode')

        # Reemplazar placeholders
        for key, value in datos.items():
            # Limpiar valor de caracteres problemáticos
            clean_value = limpiar_texto(str(value))
            xml_string = xml_string.replace(key, clean_value)

        # Escribir XML modificado
        with open(document_path, 'w', encoding='utf-8') as file:
            file.write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n')
            file.write(xml_string)

        crear_docx(ruta_archivo)

    except Exception as e:
        print(f"Error al generar factura: {e}")
        raise
    finally:
        if os.path.exists('documento_tmp'):
            shutil.rmtree('documento_tmp')


def limpiar_texto(texto):
    """
    Limpia el texto de caracteres problemáticos para Word
    """
    # Remover/reemplazar caracteres de control
    import re

    # Remover caracteres de control excepto tab, newline, carriage return
    texto = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', texto)

    # Reemplazar saltos de línea por formato Word
    texto = texto.replace('\n', '</w:t><w:br/><w:t>')
    texto = texto.replace('\r', '')

    # Escapar caracteres XML
    texto = escape_xml_content(texto)

    return texto


# Función de diagnóstico para detectar problemas
def diagnosticar_datos(datos):
    """
    Diagnostica posibles problemas en los datos
    """
    problemas = []

    for key, value in datos.items():
        valor_str = str(value)

        # Verificar caracteres especiales
        if any(char in valor_str for char in ['&', '<', '>', '"', "'"]):
            problemas.append(f"Caracteres XML especiales en {key}: {value}")

        # Verificar caracteres de control
        import re
        if re.search(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', valor_str):
            problemas.append(f"Caracteres de control en {key}: {repr(value)}")

        # Verificar codificación
        try:
            valor_str.encode('utf-8')
        except UnicodeEncodeError as e:
            problemas.append(f"Problema de codificación en {key}: {e}")

    return problemas


# Ejemplo de uso con manejo de errores
def ejemplo_uso():
    datos = {
        '{{CLIENTE}}': 'Juan Pérez & Asociados',
        '{{MONTO}}': '$1,234.56',
        '{{FECHA}}': '2024-03-15',
        '{{DESCRIPCION}}': 'Servicios de consultoría\nPeriodo: Marzo 2024'
    }

    # Diagnosticar problemas antes de generar
    problemas = diagnosticar_datos(datos)
    if problemas:
        print("Problemas detectados:")
        for problema in problemas:
            print(f"- {problema}")

    try:
        generar_factura(datos, 'factura_generada.docx')
        print("Factura generada exitosamente")
    except Exception as e:
        print(f"Error: {e}")
        # Intentar con método alternativo
        print("Intentando método alternativo...")
        generar_factura_xml_safe(datos, 'factura_generada.docx')