import tkinter as tk

from tkinter import messagebox
from tkinter import ttk
from edicion import personalizar_bienvenida, personalizar_inicio, personalizar_ventas, personalizar_productos, personalizar_antiguedad, personalizar_ventasnetas

def mostrar_inicio(): # Programa Contable
    global inicio
    inicio = tk.Tk()
    inicio.title("Programa Contable")
    inicio.geometry("400x350")

    # Frame para centrar los widgets y aplicar edición
    frame_centro = tk.Frame(inicio, bg="#e0f7fa")
    frame_centro.pack(expand=True, fill="both")

    # Personalización de bienvenida
    personalizar_bienvenida(frame_centro)

    boton_entrar = tk.Button(frame_centro, text="Entrar a Cuentas por Cobrar", command=abrir_principal)
    boton_entrar.pack(pady=10)

    boton_entrar_similar = tk.Button(frame_centro, text="Entrar a Inversion", command=abrir_principal_secundaria)
    boton_entrar_similar.pack(pady=10)

    inicio.mainloop()

def regresar_a_inicio(ventana):
    ventana.destroy()
    mostrar_inicio()

def abrir_principal(): # Cuentas por Cobrar
    inicio.destroy()

    ventana = tk.Tk()
    ventana.title("Provison de Cuentas por Cobrar")   
    ventana.geometry("700x500")

    notebook = ttk.Notebook(ventana)
    notebook.pack(fill='both', expand=True)

    # Pestaña 1
    frame1 = tk.Frame(notebook)
    notebook.add(frame1, text='Inicio')
    personalizar_inicio(frame1)
    boton = tk.Button(frame1, text="Saludar", command=lambda: messagebox.showinfo("Saludo", "¡Hola, bienvenido a la app de calculo para provison de cuentas por cobrar!"))
    boton.pack(pady=10)
    boton_regresar = tk.Button(frame1, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar.pack(pady=10)

    # Pestaña 2
    frame2 = tk.Frame(notebook)
    notebook.add(frame2, text='En base a la antiguedad')
    personalizar_antiguedad(frame2)

    # --- TABLA DINÁMICA PESTAÑA 2 ---
    # Tratar de que al agregar datos en "Antiguedad" sean tipo fecha
    columns2 = ("ANTIGUEDAD", "CUENTA POR COBRAR", "% PERDIDA", "PROVISION")
    tabla2 = ttk.Treeview(frame2, columns=columns2, show="headings")
    for col in columns2:
        tabla2.heading(col, text=col)
        tabla2.column(col, width=150)
    tabla2.pack(pady=10)

    # Etiqueta para mostrar el total de provisiones
    total_provision_var = tk.StringVar(value="Total PROVISION: 0.00")
    label_total_provision = tk.Label(frame2, textvariable=total_provision_var, font=("Arial", 12, "bold"))
    label_total_provision.pack(pady=5)

    def actualizar_total_provision():
        total = 0.0
        for item in tabla2.get_children():
            valores = tabla2.item(item, "values")
            try:
                total += float(valores[3])
            except (IndexError, ValueError):
                continue
        total_provision_var.set(f"Total PROVISION: {total:.2f}")

    def mostrar_formulario_pestana2():
        form = tk.Toplevel()
        form.title("Agregar fila")
        entradas = []
        # Solicitar antigüedad mínima y máxima
        tk.Label(form, text="Antigüedad Mínima").grid(row=0, column=0, padx=5, pady=5)
        entrada_min = tk.Entry(form)
        entrada_min.grid(row=0, column=1, padx=5, pady=5)
        entradas.append(entrada_min)
        tk.Label(form, text="Antigüedad Máxima").grid(row=1, column=0, padx=5, pady=5)
        entrada_max = tk.Entry(form)
        entrada_max.grid(row=1, column=1, padx=5, pady=5)
        entradas.append(entrada_max)
        # Las siguientes columnas
        for i, col in enumerate(columns2[1:-1]):  # Saltar antigüedad y PROVISION
            tk.Label(form, text=col).grid(row=i+2, column=0, padx=5, pady=5)
            entrada = tk.Entry(form)
            entrada.grid(row=i+2, column=1, padx=5, pady=5)
            entradas.append(entrada)
        def guardar():
            try:
                antiguedad_min = entradas[0].get()
                antiguedad_max = entradas[1].get()
                cuenta = float(entradas[2].get())
                perdida = float(entradas[3].get())
                # Validar que los mínimos y máximos sean números
                if not antiguedad_min or not antiguedad_max:
                    messagebox.showwarning("Campos vacíos", "Por favor, completa los campos de antigüedad.")
                    return
                antiguedad_str = f"{antiguedad_min}-{antiguedad_max}"
                provision = cuenta * (perdida / 100) # Calculo de la provision
                valores = [antiguedad_str, f"{cuenta:.2f}", f"{perdida:.2f}", f"{provision:.2f}"]
                if all(e.get() for e in entradas):
                    tabla2.insert("", "end", values=valores)
                    form.destroy()
                    actualizar_total_provision()
                else:
                    messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos.")
            except ValueError:
                messagebox.showerror("Error", "Cuenta por cobrar y % perdida deben ser números.")
        boton_guardar = tk.Button(form, text="Guardar", command=guardar)
        boton_guardar.grid(row=len(entradas), column=0, columnspan=2, pady=10)

    boton_agregar2 = tk.Button(frame2, text="Agregar fila", command=mostrar_formulario_pestana2)
    boton_agregar2.pack(pady=5)
    # --- FIN TABLA DINÁMICA PESTAÑA 2 ---

    boton_regresar2 = tk.Button(frame2, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar2.pack(pady=10)

    # Pestaña 3
    frame3 = tk.Frame(notebook)
    notebook.add(frame3, text='En base a las ventas netas')
    personalizar_ventasnetas(frame3)

    # --- TABLA DINÁMICA PESTAÑA 3 ---
    # Tratar de que al agregar datos en "FECHAS" sean tipo fecha
    columns3 = ("FECHAS", "CUENTA POR COBRAR", "PERDIDAS REALES")
    tabla3 = ttk.Treeview(frame3, columns=columns3, show="headings")
    for col in columns3:
        tabla3.heading(col, text=col)
        tabla3.column(col, width=150)
    tabla3.pack(pady=10)
    tabla3.insert("", "end", values=("Dato 1", "Dato 2", "Dato 3"))

    # Etiquetas para mostrar los totales
    total_cuentas_var = tk.StringVar(value="Total CUENTA POR COBRAR: 0.00")
    total_perdidas_var = tk.StringVar(value="Total PERDIDAS REALES: 0.00")
    label_total_cuentas = tk.Label(frame3, textvariable=total_cuentas_var, font=("Arial", 12, "bold"))
    label_total_perdidas = tk.Label(frame3, textvariable=total_perdidas_var, font=("Arial", 12, "bold"))
    label_total_cuentas.pack(pady=2)
    label_total_perdidas.pack(pady=2)

    def actualizar_totales_tabla3():
        total_cuentas = 0.0
        total_perdidas = 0.0
        for item in tabla3.get_children():
            valores = tabla3.item(item, "values")
            try:
                total_cuentas += float(valores[1])
            except (IndexError, ValueError):
                pass
            try:
                total_perdidas += float(valores[2])
            except (IndexError, ValueError):
                pass
        total_cuentas_var.set(f"Total CUENTA POR COBRAR: {total_cuentas:.2f}")
        total_perdidas_var.set(f"Total PERDIDAS REALES: {total_perdidas:.2f}")

    def mostrar_formulario_pestana3():
        form = tk.Toplevel()
        form.title("Agregar fila")
        entradas = []
        for i, col in enumerate(columns3):
            tk.Label(form, text=col).grid(row=i, column=0, padx=5, pady=5)
            entrada = tk.Entry(form)
            entrada.grid(row=i, column=1, padx=5, pady=5)
            entradas.append(entrada)
        def guardar():
            valores = [e.get() for e in entradas]
            if all(valores):
                tabla3.insert("", "end", values=valores)
                form.destroy()
                actualizar_totales_tabla3()
            else:
                messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos.")
        boton_guardar = tk.Button(form, text="Guardar", command=guardar)
        boton_guardar.grid(row=len(columns3), column=0, columnspan=2, pady=10)

    boton_agregar3 = tk.Button(frame3, text="Agregar fila", command=mostrar_formulario_pestana3)
    boton_agregar3.pack(pady=5)
    # --- FIN TABLA DINÁMICA PESTAÑA 3 ---

    boton_regresar3 = tk.Button(frame3, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar3.pack(pady=10)

    ventana.mainloop()

def abrir_principal_secundaria(): # Entrar a Inversion
    inicio.destroy()

    ventana = tk.Tk()
    ventana.title("App de Ventas 2")
    ventana.geometry("700x500")

    notebook = ttk.Notebook(ventana)
    notebook.pack(fill='both', expand=True)

    # Pestaña 1
    frame1 = tk.Frame(notebook)
    notebook.add(frame1, text='Inicio')
    personalizar_inicio(frame1)
    boton = tk.Button(frame1, text="Saludar", command=lambda: messagebox.showinfo("Saludo", "¡Hola, esta es la venta similar!"))
    boton.pack(pady=10)

    boton_regresar = tk.Button(frame1, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar.pack(pady=10)

    # Pestaña 2 
    frame2 = tk.Frame(notebook)
    notebook.add(frame2, text='Ventas')
    personalizar_ventas(frame2)
    boton_regresar2 = tk.Button(frame2, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar2.pack(pady=10)

    # Pestaña 3
    frame3 = tk.Frame(notebook)
    notebook.add(frame3, text='Productos')
    personalizar_productos(frame3)
    boton_regresar3 = tk.Button(frame3, text="Regresar", command=lambda: regresar_a_inicio(ventana))
    boton_regresar3.pack(pady=10)

    ventana.mainloop()

mostrar_inicio()