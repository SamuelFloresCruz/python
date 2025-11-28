import tkinter as tk
from tkinter import messagebox, simpledialog

class Libro:
    def __init__(self, isbn, titulo, autor):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return True
        return False

    def devolver(self):
        self.disponible = True

class Usuario:
    def __init__(self, id_usuario, nombre):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.libros_prestados = []

    def tomar_prestado(self, libro):
        if libro.prestar():
            self.libros_prestados.append(libro)
            return True
        return False

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            libro.devolver()
            self.libros_prestados.remove(libro)

class Biblioteca:
    def __init__(self):
        self.catalogo = []
        self.usuarios = []

    def agregar_libro(self, libro):
        self.catalogo.append(libro)

    def registrar_usuario(self, usuario):
        self.usuarios.append(usuario)

    def buscar_libro(self, titulo):
        return next((libro for libro in self.catalogo if libro.titulo == titulo), None)

class BibliotecaGUI:
    def __init__(self, root):
        self.biblioteca = Biblioteca()
        self.root = root
        self.root.title("Biblioteca")
        self.root.geometry("450x600")  # Ventana más grande

        self.frame = tk.Frame(root, padx=20, pady=20)
        self.frame.pack(expand=True)

        tk.Label(self.frame, text="Biblioteca", font=("Arial", 18, "bold")).pack(pady=10)

        botones = [
            ("Agregar Libro", self.agregar_libro),
            ("Registrar Usuario", self.registrar_usuario),
            ("Tomar Prestado", self.tomar_prestado),
            ("Devolver Libro", self.devolver_libro)
        ]

        for texto, comando in botones:
            tk.Button(self.frame, text=texto, font=("Arial", 14), height=2, width=20, command=comando).pack(pady=5)

        # Registro de eventos
        self.registro = tk.Text(root, height=10, width=50, font=("Arial", 12))
        self.registro.pack(pady=10)
        self.registro.insert(tk.END, "Registro de acciones:\n")
        self.registro.config(state=tk.DISABLED)  # Modo solo lectura

    def agregar_libro(self):
        isbn = simpledialog.askstring("Input", "ISBN del libro:")
        titulo = simpledialog.askstring("Input", "Título del libro:")
        autor = simpledialog.askstring("Input", "Autor del libro:")
        if isbn and titulo and autor:
            libro = Libro(isbn, titulo, autor)
            self.biblioteca.agregar_libro(libro)
            messagebox.showinfo("Éxito", "Libro agregado exitosamente")
            self.agregar_registro(f"Libro agregado: {titulo} - {autor}")
    
    def registrar_usuario(self):
        id_usuario = simpledialog.askstring("Input", "ID del usuario:")
        nombre = simpledialog.askstring("Input", "Nombre del usuario:")
        if id_usuario and nombre:
            usuario = Usuario(id_usuario, nombre)
            self.biblioteca.registrar_usuario(usuario)
            messagebox.showinfo("Éxito", "Usuario registrado exitosamente")
            self.agregar_registro(f"Usuario registrado: {nombre}")

    def tomar_prestado(self):
        user_id = simpledialog.askstring("Input", "ID del usuario:")
        titulo = simpledialog.askstring("Input", "Título del libro:")
        usuario = next((u for u in self.biblioteca.usuarios if u.id_usuario == user_id), None)
        libro = self.biblioteca.buscar_libro(titulo)
        if usuario and libro and usuario.tomar_prestado(libro):
            messagebox.showinfo("Éxito", "Libro prestado exitosamente")
            self.agregar_registro(f"Libro prestado: {titulo} por {usuario.nombre}")
        else:
            messagebox.showerror("Error", "Usuario o libro no encontrado o libro no disponible")

    def devolver_libro(self):
        user_id = simpledialog.askstring("Input", "ID del usuario:")
        titulo = simpledialog.askstring("Input", "Título del libro:")
        usuario = next((u for u in self.biblioteca.usuarios if u.id_usuario == user_id), None)
        libro = self.biblioteca.buscar_libro(titulo)
        if usuario and libro:
            usuario.devolver_libro(libro)
            messagebox.showinfo("Éxito", "Libro devuelto exitosamente")
            self.agregar_registro(f"Libro devuelto: {titulo} por {usuario.nombre}")
        else:
            messagebox.showerror("Error", "Usuario o libro no encontrado")

    def agregar_registro(self, mensaje):
        self.registro.config(state=tk.NORMAL)  # Permitir edición
        self.registro.insert(tk.END, mensaje + "\n")
        self.registro.config(state=tk.DISABLED)  # Volver a modo solo lectura

if __name__ == "__main__":
    root = tk.Tk()
    app = BibliotecaGUI(root)
    root.mainloop()
