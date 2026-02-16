import tkinter as tk
from tkinter import messagebox
import os
from datetime import datetime

class RegistroApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Registro - Nathalia")
        self.root.geometry("450x600")
        self.root.configure(bg="#FADADD") # Rosa pastel

        self.crear_interfaz()

    def crear_interfaz(self):
        # Titulo principal sin acentos
        titulo = tk.Label(self.root, text="REGISTRO DE USUARIO", font=("Helvetica", 16, "bold"), 
                         bg="#FADADD", fg="#D147A3")
        titulo.pack(pady=20)

        # Contenedor de campos
        frame = tk.Frame(self.root, bg="#FADADD")
        frame.pack(padx=20, fill="x")

        # Lista de campos para el formulario
        self.campos = ["Nombre", "Apellido", "Edad", "Estatura", "Telefono"]
        self.entradas = {}

        for campo in self.campos:
            lbl = tk.Label(frame, text=f"{campo}:", bg="#FADADD", font=("Arial", 10, "bold"))
            lbl.pack(anchor="w", pady=(5, 0))
            
            ent = tk.Entry(frame, font=("Arial", 11), bd=2, relief="flat")
            ent.pack(fill="x", pady=5)
            self.entradas[campo] = ent

        # Genero sin acentos
        tk.Label(frame, text="Genero:", bg="#FADADD", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
        self.var_genero = tk.StringVar(value="No especificado")
        
        rb_frame = tk.Frame(frame, bg="#FADADD")
        rb_frame.pack(fill="x")
        
        tk.Radiobutton(rb_frame, text="Masculino", variable=self.var_genero, value="Masculino", 
                       bg="#FADADD").pack(side="left")
        tk.Radiobutton(rb_frame, text="Femenino", variable=self.var_genero, value="Femenino", 
                       bg="#FADADD").pack(side="left", padx=20)

        # Boton Guardar
        btn_guardar = tk.Button(self.root, text="GUARDAR DATOS", bg="#98FB98", fg="black", 
                               command=self.guardar_datos, font=("Arial", 10, "bold"), height=2)
        btn_guardar.pack(fill="x", padx=40, pady=(30, 10))

        # Boton Borrar
        btn_borrar = tk.Button(self.root, text="BORRAR TODO", bg="#FF6347", fg="white", 
                              command=self.limpiar_campos, font=("Arial", 10, "bold"))
        btn_borrar.pack(fill="x", padx=40)

    def guardar_datos(self):
        # Obtener valores
        nombre = self.entradas["Nombre"].get()
        apellido = self.entradas["Apellido"].get()
        edad = self.entradas["Edad"].get()
        estatura = self.entradas["Estatura"].get()
        telefono = self.entradas["Telefono"].get()
        genero = self.var_genero.get()
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        # Validacion de campos obligatorios
        if not nombre or not telefono:
            messagebox.showwarning("Atencion", "Nombre y Telefono son obligatorios")
            return

        # Formato de texto para el archivo TXT
        ticket = (
            "==============================\n"
            f"FECHA: {fecha}\n"
            f"NOMBRE: {nombre} {apellido}\n"
            f"EDAD: {edad}\n"
            f"ESTATURA: {estatura}\n"
            f"TELEFONO: {telefono}\n"
            f"GENERO: {genero}\n"
            "==============================\n\n"
        )

        archivo = "registros_python.txt"

        try:
            # Se usa 'a' para agregar al final (append)
            with open(archivo, "a", encoding="utf-8") as f:
                f.write(ticket)
            
            messagebox.showinfo("Exito", f"Datos de {nombre} guardados correctamente")
            self.limpiar_campos()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo: {e}")

    def limpiar_campos(self):
        for ent in self.entradas.values():
            ent.delete(0, tk.END)
        self.var_genero.set("No especificado")
        self.entradas["Nombre"].focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = RegistroApp(root)
    root.mainloop()