import os
import random
import shutil
import zipfile
from datetime import datetime

import flet as ft
from generar import generar_factura

# INFORMACIoN DE LA EMPRESA (con valores por defecto)
nombre_empresa = ft.TextField(
    label='Nombre Empresa *',
    hint_text="Nombre de la empresa",
    width=300,
    value="Mi Empresa S.A. de C.V."
)

direccion_empresa = ft.TextField(
    label='Direccion Empresa *',
    hint_text="Direccion de la empresa",
    width=300,
    value="Av. Principal #123"
)

ciudad_empresa = ft.TextField(
    label='Ciudad Empresa *',
    hint_text="Ciudad de la empresa",
    width=300,
    value="Ciudad de Mexico"
)

codigo_postal_empresa = ft.TextField(
    label='Codigo Postal Empresa *',
    hint_text="Codigo postal de la empresa",
    width=300,
    value="12345"
)

telefono_empresa = ft.TextField(
    label='Telefono Empresa *',
    hint_text="Telefono de la empresa",
    width=300,
    value="55-1234-5678"
)

email_empresa = ft.TextField(
    label='Email Empresa *',
    hint_text="Email de la empresa",
    width=300,
    value="contacto@miempresa.com"
)

rfc_empresa = ft.TextField(
    label='RFC Empresa *',
    hint_text="RFC de la empresa",
    width=300,
    value="ABC123456789"
)


# DATOS DE LA FACTURA
def generar_numero_factura():
    return ''.join([str(random.randint(0, 9)) for _ in range(8)])


numero_factura = ft.TextField(
    label='Numero Factura *',
    hint_text="Numero de factura",
    width=300,
    value=generar_numero_factura(),
    read_only=True
)

fecha_factura = ft.DatePicker(
    first_date=datetime(2020, 1, 1),
    last_date=datetime(2030, 12, 31),
    value=datetime.now()
)

fecha_vencimiento = ft.DatePicker(
    first_date=datetime(2020, 1, 1),
    last_date=datetime(2030, 12, 31)
)

fecha_factura_text = ft.TextField(
    label='Fecha Factura *',
    hint_text="Seleccionar fecha",
    width=300,
    read_only=True,
    value=datetime.now().strftime("%Y-%m-%d")
)

fecha_vencimiento_text = ft.TextField(
    label='Fecha Vencimiento',
    hint_text="Seleccionar fecha",
    width=300,
    read_only=True
)

# INFORMACIoN DEL CLIENTE
nombre_cliente = ft.TextField(
    label='Nombre Cliente *',
    hint_text="Nombre del cliente",
    width=300
)

direccion_cliente = ft.TextField(
    label='Direccion Cliente *',
    hint_text="Direccion del cliente",
    width=300
)

ciudad_cliente = ft.TextField(
    label='Ciudad Cliente *',
    hint_text="Ciudad del cliente",
    width=300
)

codigo_postal_cliente = ft.TextField(
    label='Codigo Postal Cliente',
    hint_text="Codigo postal del cliente",
    width=300
)

rfc_cliente = ft.TextField(
    label='RFC Cliente *',
    hint_text="RFC del cliente",
    width=300
)

# PRODUCTOS/SERVICIOS - LÍNEA 1
descripcion_1 = ft.TextField(
    label='Descripcion 1 *',
    hint_text="Descripcion del producto/servicio",
    width=300
)

cantidad_1 = ft.TextField(
    label='Cantidad 1 *',
    hint_text="Cantidad",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

precio_1 = ft.TextField(
    label='Precio Unitario 1 *',
    hint_text="Precio unitario",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

subtotal_1 = ft.TextField(
    label='Subtotal 1',
    hint_text="Subtotal línea 1",
    width=300,
    read_only=True
)

# PRODUCTOS/SERVICIOS - LÍNEA 2
descripcion_2 = ft.TextField(
    label='Descripcion 2',
    hint_text="Descripcion del producto/servicio",
    width=300
)

cantidad_2 = ft.TextField(
    label='Cantidad 2',
    hint_text="Cantidad",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

precio_2 = ft.TextField(
    label='Precio Unitario 2',
    hint_text="Precio unitario",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

subtotal_2 = ft.TextField(
    label='Subtotal 2',
    hint_text="Subtotal línea 2",
    width=300,
    read_only=True
)

# PRODUCTOS/SERVICIOS - LÍNEA 3
descripcion_3 = ft.TextField(
    label='Descripcion 3',
    hint_text="Descripcion del producto/servicio",
    width=300
)

cantidad_3 = ft.TextField(
    label='Cantidad 3',
    hint_text="Cantidad",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

precio_3 = ft.TextField(
    label='Precio Unitario 3',
    hint_text="Precio unitario",
    width=300,
    keyboard_type=ft.KeyboardType.NUMBER
)

subtotal_3 = ft.TextField(
    label='Subtotal 3',
    hint_text="Subtotal línea 3",
    width=300,
    read_only=True
)

# TOTALES
subtotal_total = ft.TextField(
    label='Subtotal Total',
    hint_text="Subtotal total",
    width=300,
    read_only=True
)

iva = ft.TextField(
    label='IVA (16%)',
    hint_text="IVA (16%)",
    width=300,
    read_only=True
)

total_final = ft.TextField(
    label='Total Final',
    hint_text="Total final",
    width=300,
    read_only=True
)

# FORMA Y MÉTODO DE PAGO
forma_pago = ft.Dropdown(
    label="Forma de Pago *",
    width=300,
    options=[
        ft.dropdown.Option("01 - Efectivo"),
        ft.dropdown.Option("02 - Cheque nominativo"),
        ft.dropdown.Option("03 - Transferencia electronica"),
        ft.dropdown.Option("04 - Tarjeta de crédito"),
        ft.dropdown.Option("28 - Tarjeta de débito"),
        ft.dropdown.Option("99 - Por definir"),
    ]
)

metodo_pago = ft.Dropdown(
    label="Método de Pago *",
    width=300,
    options=[
        ft.dropdown.Option("PUE - Pago en una sola exhibicion"),
        ft.dropdown.Option("PPD - Pago en parcialidades o diferido"),
    ]
)

# CONDICIONES DINÁMICAS
condiciones_list = []
condiciones_container = ft.Column()


def agregar_condicion(e):
    if len(condiciones_list) < 3:
        nueva_condicion = ft.TextField(
            label=f'Condicion {len(condiciones_list) + 1}',
            hint_text=f"Condicion {len(condiciones_list) + 1}",
            width=300
        )
        condiciones_list.append(nueva_condicion)

        # Crear fila con campo y boton de eliminar
        fila_condicion = ft.Row([
            nueva_condicion,
            ft.IconButton(
                icon=ft.Icons.DELETE,
                on_click=lambda e, idx=len(condiciones_list) - 1: eliminar_condicion(e, idx)
            )
        ])

        condiciones_container.controls.append(fila_condicion)
        condiciones_container.update()


def eliminar_condicion(e, index):
    if 0 <= index < len(condiciones_list):
        condiciones_list.pop(index)
        condiciones_container.controls.pop(index)
        # Reindexar las condiciones restantes
        for i, control in enumerate(condiciones_container.controls):
            control.controls[0].label = f'Condicion {i + 1}'
            control.controls[0].hint_text = f'Condicion {i + 1}'
        condiciones_container.update()


btn_agregar_condicion = ft.ElevatedButton(
    "Agregar Condicion",
    icon=ft.Icons.ADD,
    on_click=agregar_condicion
)

# OBSERVACIONES
observaciones = ft.TextField(
    label='Observaciones',
    hint_text="Observaciones adicionales",
    width=300,
    multiline=True,
    min_lines=3
)


def validar_campos():
    errores = []

    # Validar campos requeridos de empresa
    if not nombre_empresa.value: errores.append("Nombre de empresa es requerido")
    if not direccion_empresa.value: errores.append("Direccion de empresa es requerida")
    if not ciudad_empresa.value: errores.append("Ciudad de empresa es requerida")
    if not codigo_postal_empresa.value: errores.append("Codigo postal de empresa es requerido")
    if not telefono_empresa.value: errores.append("Teléfono de empresa es requerido")
    if not email_empresa.value: errores.append("Email de empresa es requerido")
    if not rfc_empresa.value: errores.append("RFC de empresa es requerido")

    # Validar campos requeridos de cliente
    if not nombre_cliente.value: errores.append("Nombre de cliente es requerido")
    if not direccion_cliente.value: errores.append("Direccion de cliente es requerida")
    if not ciudad_cliente.value: errores.append("Ciudad de cliente es requerida")
    if not rfc_cliente.value: errores.append("RFC de cliente es requerido")

    # Validar al menos una línea de producto
    if not descripcion_1.value: errores.append("Descripcion 1 es requerida")
    if not cantidad_1.value: errores.append("Cantidad 1 es requerida")
    if not precio_1.value: errores.append("Precio 1 es requerido")

    # Validar forma y método de pago
    if not forma_pago.value: errores.append("Forma de pago es requerida")
    if not metodo_pago.value: errores.append("Método de pago es requerido")

    return errores


def calcular_subtotal(cantidad_field, precio_field, subtotal_field):
    try:
        cantidad = float(cantidad_field.value or "0")
        precio = float(precio_field.value or "0")
        subtotal = cantidad * precio
        subtotal_field.value = f"{subtotal:.2f}"
        subtotal_field.update()
        calcular_totales()
    except ValueError:
        subtotal_field.value = "0.00"
        subtotal_field.update()


def calcular_totales():
    try:
        sub1 = float(subtotal_1.value or "0")
        sub2 = float(subtotal_2.value or "0")
        sub3 = float(subtotal_3.value or "0")

        subtotal = sub1 + sub2 + sub3
        iva_valor = subtotal * 0.16
        total = subtotal + iva_valor

        subtotal_total.value = f"{subtotal:.2f}"
        iva.value = f"{iva_valor:.2f}"
        total_final.value = f"{total:.2f}"

        subtotal_total.update()
        iva.update()
        total_final.update()
    except ValueError:
        pass


# Event handlers para cálculos automáticos
def on_cantidad1_change(e):
    calcular_subtotal(cantidad_1, precio_1, subtotal_1)


def on_precio1_change(e):
    calcular_subtotal(cantidad_1, precio_1, subtotal_1)


def on_cantidad2_change(e):
    calcular_subtotal(cantidad_2, precio_2, subtotal_2)


def on_precio2_change(e):
    calcular_subtotal(cantidad_2, precio_2, subtotal_2)


def on_cantidad3_change(e):
    calcular_subtotal(cantidad_3, precio_3, subtotal_3)


def on_precio3_change(e):
    calcular_subtotal(cantidad_3, precio_3, subtotal_3)


# Asignar event handlers
cantidad_1.on_change = on_cantidad1_change
precio_1.on_change = on_precio1_change
cantidad_2.on_change = on_cantidad2_change
precio_2.on_change = on_precio2_change
cantidad_3.on_change = on_cantidad3_change
precio_3.on_change = on_precio3_change


# def generar_factura(datos, ruta_archivo):
#     shutil.copytree('plantilla', 'documento_tmp')
#     with open('document.xml', 'r',encoding='utf-8') as file:
#         data = file.read()
#         for key, value in datos.items():
#             data = data.replace(key, value)
#
#     with open('documento_tmp/word/document.xml', 'w',encoding='utf-8') as file:
#         file.write(data)
#
#     with zipfile.ZipFile(ruta_archivo, 'w',zipfile.ZIP_DEFLATED) as zipf:
#         for root, dirs, files in os.walk('documento_tmp'):
#             for file in files:
#                 file_path = os.path.join(root, file)
#                 arc_path = os.path.relpath(file_path, 'documento_tmp')
#                 zipf.write(file_path, arc_path)
#     shutil.rmtree('documento_tmp')


def main(page: ft.Page):
    page.scroll = "always"
    page.window_width = 700
    titulo = ft.Text("Editor de Plantillas de Word para Facturas",
                     style=ft.TextThemeStyle.HEADLINE_LARGE)

    # Variable global para almacenar datos
    datos_para_guardar = {}

    def guardar_archivo_resultado(e: ft.FilePickerResultEvent):
        if e.path:
            try:
                # Asegurar que termine en .docx
                if not e.path.endswith('.docx'):
                    ruta_final = e.path + '.docx'
                else:
                    ruta_final = e.path

                generar_factura(datos_para_guardar, ruta_final)

                # Mostrar diálogo de éxito
                dialogo_exito = ft.AlertDialog(
                    title=ft.Text("Factura Generada"),
                    content=ft.Text(f"La factura se ha guardado correctamente en:\n{ruta_final}"),
                    actions=[
                        ft.TextButton("OK", on_click=lambda e: page.close(dialogo_exito))
                    ]
                )
                page.open(dialogo_exito)

            except Exception as error:
                # Mostrar diálogo de error
                dialogo_error_guardado = ft.AlertDialog(
                    title=ft.Text("Error al Guardar"),
                    content=ft.Text(f"No se pudo guardar la factura:\n{str(error)}"),
                    actions=[
                        ft.TextButton("OK", on_click=lambda e: page.close(dialogo_error_guardado))
                    ]
                )
                page.open(dialogo_error_guardado)

    # FilePicker para guardar archivo
    save_file_dialog = ft.FilePicker(on_result=guardar_archivo_resultado)
    page.overlay.append(save_file_dialog)

    def abrir_fecha_factura(e):
        fecha_factura.open = True
        page.update()

    def abrir_fecha_vencimiento(e):
        fecha_vencimiento.open = True
        page.update()

    def cambio_fecha_factura(e):
        fecha_factura_text.value = fecha_factura.value.strftime("%Y-%m-%d")
        fecha_factura_text.update()

    def cambio_fecha_vencimiento(e):
        fecha_vencimiento_text.value = fecha_vencimiento.value.strftime("%Y-%m-%d")
        fecha_vencimiento_text.update()

    fecha_factura.on_change = cambio_fecha_factura
    fecha_vencimiento.on_change = cambio_fecha_vencimiento

    def obtener_datos(e):
        nonlocal datos_para_guardar
        errores = validar_campos()

        if errores:
            dialogo_error = ft.AlertDialog(
                title=ft.Text("Errores de validacion"),
                content=ft.Text("\n".join(errores)),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: page.close(dialogo_error))
                ]
            )
            page.open(dialogo_error)
            return

        # Obtener condiciones dinámicas
        condiciones_valores = []
        for condicion in condiciones_list:
            if condicion.value:
                condiciones_valores.append(condicion.value)

        # Rellenar hasta 3 condiciones
        while len(condiciones_valores) < 3:
            condiciones_valores.append("")

        datos_para_guardar = {
            # INFORMACIoN DE LA EMPRESA
            "%NOMBRE_EMPRESA%": str(nombre_empresa.value),
            "%DIRECCION_EMPRESA%": str(direccion_empresa.value),
            "%CIUDAD_EMPRESA%": str(ciudad_empresa.value),
            "%CODIGO_POSTAL_EMPRESA%": str(codigo_postal_empresa.value),
            "%TELEFONO_EMPRESA%": str(telefono_empresa.value),
            "%EMAIL_EMPRESA%": str(email_empresa.value),
            "%RFC_EMPRESA%": str(rfc_empresa.value),

            # DATOS DE LA FACTURA
            "%NUMERO_FACTURA%": str(numero_factura.value),
            "%FECHA_FACTURA%": str(fecha_factura_text.value),
            "%FECHA_VENCIMIENTO%": str(fecha_vencimiento_text.value),

            # INFORMACIoN DEL CLIENTE
            "%NOMBRE_CLIENTE%": str(nombre_cliente.value),
            "%DIRECCION_CLIENTE%": str(direccion_cliente.value),
            "%CIUDAD_CLIENTE%": str(ciudad_cliente.value),
            "%CODIGO_POSTAL_CLIENTE%": str(codigo_postal_cliente.value),
            "%RFC_CLIENTE%": str(rfc_cliente.value),

            # PRODUCTOS/SERVICIOS - LÍNEA 1
            "%DESCRIPCION_1%": str(descripcion_1.value),
            "%CANTIDAD_1%": str(cantidad_1.value),
            "%PRECIO_1%": str(precio_1.value),
            "%SUBTOTAL_1%": str(subtotal_1.value),

            # PRODUCTOS/SERVICIOS - LÍNEA 2
            "%DESCRIPCION_2%": str(descripcion_2.value),
            "%CANTIDAD_2%": str(cantidad_2.value),
            "%PRECIO_2%": str(precio_2.value),
            "%SUBTOTAL_2%": str(subtotal_2.value),

            # PRODUCTOS/SERVICIOS - LÍNEA 3
            "%DESCRIPCION_3%": str(descripcion_3.value),
            "%CANTIDAD_3%": str(cantidad_3.value),
            "%PRECIO_3%": str(precio_3.value),
            "%SUBTOTAL_3%": str(subtotal_3.value),

            # TOTALES
            "%SUBTOTAL_TOTAL%": str(subtotal_total.value),
            "%IVA%": str(iva.value),
            "%TOTAL_FINAL%": str(total_final.value),

            # FORMA Y MÉTODO DE PAGO
            "%FORMA_PAGO%": str(forma_pago.value),
            "%METODO_PAGO%": str(metodo_pago.value),

            # CONDICIONES
            "%CONDICION_1%": str(condiciones_valores[0] if len(condiciones_valores) > 0 else ""),
            "%CONDICION_2%": str(condiciones_valores[1] if len(condiciones_valores) > 1 else ""),
            "%CONDICION_3%": str(condiciones_valores[2] if len(condiciones_valores) > 2 else ""),

            # OBSERVACIONES
            "%OBSERVACIONES%": str(observaciones.value),
        }

        # Abrir diálogo para guardar archivo
        nombre_sugerido = f"Factura_{numero_factura.value}_{nombre_cliente.value or 'Cliente'}.docx"
        save_file_dialog.save_file(
            dialog_title="Guardar Factura",
            file_name=nombre_sugerido,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["docx"]
        )

    btn_generar_numero = ft.ElevatedButton(
        "Generar Nuevo Numero",
        on_click=lambda e: setattr(numero_factura, 'value', generar_numero_factura()) or numero_factura.update()
    )

    page.add(
        titulo,
        ft.Divider(),

        # SECCIoN EMPRESA
        ft.Text("INFORMACIoN DE LA EMPRESA", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        ft.Row([nombre_empresa, direccion_empresa]),
        ft.Row([ciudad_empresa, codigo_postal_empresa]),
        ft.Row([telefono_empresa, email_empresa]),
        rfc_empresa,

        ft.Divider(),

        # SECCIoN FACTURA
        ft.Text("DATOS DE LA FACTURA", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        ft.Row([numero_factura, btn_generar_numero]),
        ft.Row([
            fecha_factura_text,
            ft.ElevatedButton("📅", on_click=abrir_fecha_factura)
        ]),
        ft.Row([
            fecha_vencimiento_text,
            ft.ElevatedButton("📅", on_click=abrir_fecha_vencimiento)
        ]),
        fecha_factura,
        fecha_vencimiento,

        ft.Divider(),

        # SECCIoN CLIENTE
        ft.Text("INFORMACIoN DEL CLIENTE", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        ft.Row([nombre_cliente, direccion_cliente]),
        ft.Row([ciudad_cliente, codigo_postal_cliente]),
        rfc_cliente,

        ft.Divider(),

        # SECCIoN PRODUCTOS/SERVICIOS
        ft.Text("PRODUCTOS/SERVICIOS", style=ft.TextThemeStyle.HEADLINE_MEDIUM),

        # Línea 1
        ft.Text("Línea 1 *", style=ft.TextThemeStyle.TITLE_MEDIUM),
        ft.Row([descripcion_1, cantidad_1]),
        ft.Row([precio_1, subtotal_1]),

        # Línea 2
        ft.Text("Línea 2", style=ft.TextThemeStyle.TITLE_MEDIUM),
        ft.Row([descripcion_2, cantidad_2]),
        ft.Row([precio_2, subtotal_2]),

        # Línea 3
        ft.Text("Línea 3", style=ft.TextThemeStyle.TITLE_MEDIUM),
        ft.Row([descripcion_3, cantidad_3]),
        ft.Row([precio_3, subtotal_3]),

        ft.Divider(),

        # SECCIoN TOTALES
        ft.Text("TOTALES", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        ft.Row([subtotal_total, iva]),
        total_final,

        ft.Divider(),

        # SECCIoN PAGO
        ft.Text("FORMA DE PAGO", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        ft.Row([forma_pago, metodo_pago]),

        ft.Divider(),

        # SECCIoN CONDICIONES
        ft.Text("CONDICIONES", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        btn_agregar_condicion,
        condiciones_container,

        ft.Divider(),

        # SECCIoN OBSERVACIONES
        ft.Text("OBSERVACIONES", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
        observaciones,

        ft.Divider(),
        ft.ElevatedButton("Guardar Factura", on_click=obtener_datos,
                          style=ft.ButtonStyle(bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE)),
    )


ft.app(target=main)
