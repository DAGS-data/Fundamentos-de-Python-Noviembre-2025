
import tkinter as tk
from tkinter import messagebox

ventana = tk.Tk()
ventana.geometry("400x300")
ventana.title("Formulario de Registro")

tk.Label(ventana, text="Nombre: ").grid(row=0, column=0)
tk.Entry(ventana).grid(row=1, column=0)

tk.Label(ventana, text="Edad: ").grid(row=2, column=0)
tk.Entry(ventana).grid(row=3, column=0)

tk.Label(ventana, text="Altura: ").grid(row=4, column=0)
tk.Entry(ventana).grid(row=5, column=0)

tk.Label(ventana, text="Estado Civil: ").grid(row=6, column=0)
tk.Entry(ventana).grid(row=7, column=0)

tk.Label(ventana, text="Teléfono: ").grid(row=8, column=0)
tk.Entry(ventana).grid(row=9, column=0)

tk.Button(ventana, text="Guardar")

ventana.mainloop()