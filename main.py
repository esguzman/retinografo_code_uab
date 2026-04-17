from nicegui import ui

# Título de la interfaz
ui.label('UAB RetinoCam - Prototipo').classes('text-h4 q-ma-md')

with ui.card().classes('fixed-center'):
    ui.label('Estado: Cámara simulada (Laptop/Oficina)')
    # Este botón lanzará una notificación en la web
    ui.button('CAPTURAR FONDO DE OJO', on_click=lambda: ui.notify('¡Imagen guardada con éxito!'))
    
    # Un pequeño switch para practicar el control de los LEDs
    ui.switch('Luz Infrarroja (Enfoque)')

ui.run(title='Retinógrafo Elias')