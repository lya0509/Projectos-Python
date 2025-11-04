import tkinter as tk
from PIL import Image, ImageTk


def personalizar_bienvenida(frame):
    frame.configure(bg="#e0f7fa")

    original = Image.open("imagenes/logo.png")

    label_img = tk.Label(frame, bg="#e0f7fa")
    label_img.pack(pady=10)

    def redimensionar_logo(event):
        # Tamaño máximo y mínimo del logo
        max_ancho = 120  # <-- AJUSTA este valor para el tamaño máximo deseado
        min_ancho = 40   # <-- Tamaño mínimo
        nuevo_ancho = min(event.width - 40, original.width, max_ancho)
        if nuevo_ancho < min_ancho:
            nuevo_ancho = min_ancho
        ratio = nuevo_ancho / original.width
        nuevo_alto = int(original.height * ratio)
        imagen_resized = original.resize((nuevo_ancho, nuevo_alto), Image.LANCZOS)
        imagen_tk = ImageTk.PhotoImage(imagen_resized)
        label_img.configure(image=imagen_tk)
        label_img.image = imagen_tk

    frame.bind("<Configure>", redimensionar_logo)

    label = tk.Label(
        frame,
        text="¡Bienvenido!",
        bg="#e0f7fa",
        fg="#00796b",
        font=("Arial", 20, "bold")
    )
    label.pack(pady=10)
    subtitulo = tk.Label(
        frame,
        text="Programa sobre ----------",
        bg="#e0f7fa",
        fg="#006064",
        font=("Arial", 12, "italic")
    )
    subtitulo.pack(pady=5)

def personalizar_inicio(frame):
    frame.configure(bg="#e0f7fa")
    # Ejemplo: agregar imagen (debe ser PNG o GIF)
    # imagen = tk.PhotoImage(file="logo.png")
    # label_img = tk.Label(frame, image=imagen, bg="#e0f7fa")
    # label_img.image = imagen
    # label_img.pack(pady=10)
    label = tk.Label(frame, text="¡Bienvenido!", bg="#e0f7fa", font=("Arial", 16, "bold"))
    label.pack(pady=10)

def personalizar_antiguedad(frame):
    frame.configure(bg="#fffde7")
    # Cargar imagen original
    original = Image.open("imagenes/antiguedad.png")
    fondo = tk.Label(frame, bg="#fffde7")
    fondo.place(x=0, y=0, relwidth=1, relheight=1)

    def redimensionar_fondo(event):
        ancho = event.width
        alto = event.height
        if ancho > 0 and alto > 0:
            imagen_resized = original.resize((ancho, alto), Image.LANCZOS)
            imagen_tk = ImageTk.PhotoImage(imagen_resized)
            fondo.configure(image=imagen_tk)
            fondo.image = imagen_tk

    frame.bind("<Configure>", redimensionar_fondo)

    label = tk.Label(frame, text="En base a la antiguedad", bg="#fffde7", font=("Arial", 14, "italic"))
    label.pack(pady=10)

def personalizar_ventasnetas(frame):
    frame.configure(bg="#e8f5e9")
    # Cargar imagen original
    original = Image.open("imagenes/ventasneta.png")
    fondo = tk.Label(frame, bg="#e8f5e9")
    fondo.place(x=0, y=0, relwidth=1, relheight=1)

    def redimensionar_fondo(event):
        ancho = event.width
        alto = event.height
        if ancho > 0 and alto > 0:
            imagen_resized = original.resize((ancho, alto), Image.LANCZOS)
            imagen_tk = ImageTk.PhotoImage(imagen_resized)
            fondo.configure(image=imagen_tk)
            fondo.image = imagen_tk

    frame.bind("<Configure>", redimensionar_fondo)

    label = tk.Label(frame, text="En base a las ventas netas", bg="#e8f5e9", font=("Arial", 14))
    label.pack(pady=10)

def personalizar_ventas(frame):
    frame.configure(bg="#fffde7")
    label = tk.Label(frame, text="Zona de Ventas", bg="#fffde7", font=("Arial", 14, "italic"))
    label.pack(pady=10)

def personalizar_productos(frame):
    frame.configure(bg="#e8f5e9")
    label = tk.Label(frame, text="Catálogo de Productos", bg="#e8f5e9", font=("Arial", 14))
    label.pack(pady=10)
