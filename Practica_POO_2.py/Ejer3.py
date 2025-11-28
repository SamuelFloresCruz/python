import tkinter as tk
from tkinter import messagebox, ttk
from typing import List, Iterator

class Capitulo:
    def __init__(self, titulo: str = "", cantidad_paginas: int = 0):
        self._titulo = titulo
        self._cantidad_paginas = cantidad_paginas
    
    @property
    def titulo(self) -> str:
        return self._titulo
    
    @titulo.setter
    def titulo(self, value: str):
        self._titulo = value
    
    @property
    def cantidad_paginas(self) -> int:
        return self._cantidad_paginas
    
    @cantidad_paginas.setter
    def cantidad_paginas(self, value: int):
        if value >= 0:
            self._cantidad_paginas = value
        else:
            raise ValueError("La cantidad de páginas no puede ser negativa")

class Libro:
    def __init__(self, titulo: str = "", autor: str = "", editorial: str = "", isbn: str = ""):
        self._titulo = titulo
        self._autor = autor
        self._editorial = editorial
        self._isbn = isbn
        self._lista_capitulos: List[Capitulo] = [] 
    @property
    def titulo(self) -> str:
        return self._titulo
    
    @titulo.setter
    def titulo(self, value: str):
        self._titulo = value
    
    @property
    def autor(self) -> str:
        return self._autor
    
    @autor.setter
    def autor(self, value: str):
        self._autor = value
    
    @property
    def editorial(self) -> str:
        return self._editorial
    
    @editorial.setter
    def editorial(self, value: str):
        self._editorial = value
    
    @property
    def isbn(self) -> str:
        return self._isbn
    
    @isbn.setter
    def isbn(self, value: str):
        self._isbn = value
    
    @property
    def lista_capitulos(self) -> List[Capitulo]:
        return self._lista_capitulos
    
    def insertar_capitulo(self, capitulo: Capitulo):
        self._lista_capitulos.append(capitulo)
    
    def eliminar_capitulo(self, capitulo: Capitulo):
        if capitulo in self._lista_capitulos:
            self._lista_capitulos.remove(capitulo)
    
    def __iter__(self) -> Iterator[Capitulo]:
        return iter(self._lista_capitulos)
    
    def __del__(self):
        # Destructor - elimina todos los capítulos (composición)
        print(f"Eliminando libro '{self._titulo}' y todos sus capítulos...")
        self._lista_capitulos.clear()

class LibroApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Libros y Capítulos")
        self.libro_actual = None
        self.libros: List[Libro] = []
        
        # Configurar estilo
        self.root.configure(bg='beige')
        
        # Frame principal
        self.main_frame = tk.Frame(root, padx=10, pady=10, bg='beige')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # GroupBox para datos del libro
        self.gb_libro = tk.LabelFrame(
            self.main_frame, 
            text="Datos del Libro", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_libro.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del libro
        campos_libro = [
            ("Título:", "txt_titulo", 30),
            ("Autor:", "txt_autor", 30),
            ("Editorial:", "txt_editorial", 30),
            ("ISBN:", "txt_isbn", 20)
        ]
        
        for i, (label, attr, width) in enumerate(campos_libro):
            tk.Label(self.gb_libro, text=label, bg='beige').grid(row=i, column=0, sticky=tk.W, pady=1)
            entry = tk.Entry(self.gb_libro, width=width)
            entry.grid(row=i, column=1, sticky=tk.W, padx=5, pady=1)
            setattr(self, attr, entry)
        
        self.btn_guardar_libro = tk.Button(
            self.gb_libro, 
            text="Guardar Libro", 
            command=self.guardar_libro,
            bg='#f0f0f0'
        )
        self.btn_guardar_libro.grid(row=4, column=1, sticky=tk.E, pady=3)
        
        # GroupBox para capítulos
        self.gb_capitulos = tk.LabelFrame(
            self.main_frame, 
            text="Capítulos del Libro", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_capitulos.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos de capítulos
        campos_capitulo = [
            ("Título:", "txt_titulo_cap", 30),
            ("Páginas:", "txt_paginas_cap", 10)
        ]
        
        for i, (label, attr, width) in enumerate(campos_capitulo):
            tk.Label(self.gb_capitulos, text=label, bg='beige').grid(row=i, column=0, sticky=tk.W, pady=1)
            entry = tk.Entry(self.gb_capitulos, width=width)
            entry.grid(row=i, column=1, sticky=tk.W, padx=5, pady=1)
            setattr(self, attr, entry)
        
        self.btn_agregar_capitulo = tk.Button(
            self.gb_capitulos, 
            text="Agregar Capítulo", 
            command=self.agregar_capitulo,
            bg='#f0f0f0'
        )
        self.btn_agregar_capitulo.grid(row=2, column=1, sticky=tk.E, pady=3)
        
        # Tabla para mostrar capítulos
        style = ttk.Style()
        style.configure("Treeview", background="white", fieldbackground="white", foreground="black")
        style.map("Treeview", background=[('selected', '#0078d7')], foreground=[('selected', 'white')])
        
        self.tree = ttk.Treeview(
            self.main_frame, 
            columns=("Título", "Páginas"), 
            show="headings"
        )
        self.tree.heading("Título", text="Título")
        self.tree.heading("Páginas", text="Páginas")
        self.tree.column("Título", width=250, anchor=tk.W)
        self.tree.column("Páginas", width=80, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Lista de libros
        self.lbl_libros = tk.Label(self.main_frame, text="Libros:", bg='beige')
        self.lbl_libros.pack(anchor=tk.W, padx=5)
        
        self.lista_libros = tk.Listbox(self.main_frame, height=4, width=50)
        self.lista_libros.pack(fill=tk.X, padx=5, pady=2)
        self.lista_libros.bind('<<ListboxSelect>>', self.seleccionar_libro)
        
        # Botón para eliminar libro
        self.btn_eliminar_libro = tk.Button(
            self.main_frame, 
            text="Eliminar Libro Seleccionado", 
            command=self.eliminar_libro,
            bg='#ffcccc'
        )
        self.btn_eliminar_libro.pack(pady=5)
        
        # Cargar algunos datos de ejemplo
        self.cargar_datos_ejemplo()
    
    def cargar_datos_ejemplo(self):
        # Libro de ejemplo
        libro1 = Libro("Clean Code", "Robert C. Martin", "Prentice Hall", "978-0132350884")
        
        # Agregar capítulos
        libro1.insertar_capitulo(Capitulo("Código Limpio", 30))
        libro1.insertar_capitulo(Capitulo("Nombres con significado", 25))
        libro1.insertar_capitulo(Capitulo("Funciones", 40))
        
        self.libros.append(libro1)
        
        # Actualizar lista
        self.actualizar_lista_libros()
    
    def guardar_libro(self):
        titulo = self.txt_titulo.get()
        autor = self.txt_autor.get()
        editorial = self.txt_editorial.get()
        isbn = self.txt_isbn.get()
        
        if not titulo:
            messagebox.showerror("Error", "El título del libro es obligatorio")
            return
            
        # Verificar si es un libro nuevo o existente
        libro_existente = next((l for l in self.libros if l.titulo.lower() == titulo.lower()), None)
        
        if libro_existente:
            # Actualizar libro existente
            libro_existente.autor = autor
            libro_existente.editorial = editorial
            libro_existente.isbn = isbn
            messagebox.showinfo("Éxito", "Libro actualizado correctamente")
        else:
            # Crear nuevo libro
            nuevo_libro = Libro(titulo, autor, editorial, isbn)
            self.libros.append(nuevo_libro)
            messagebox.showinfo("Éxito", "Libro creado correctamente")
        
        self.actualizar_lista_libros()
        self.limpiar_campos_libro()
    
    def agregar_capitulo(self):
        if not self.libro_actual:
            messagebox.showerror("Error", "Primero seleccione o cree un libro")
            return
            
        try:
            titulo = self.txt_titulo_cap.get()
            paginas = int(self.txt_paginas_cap.get())
            
            if not titulo:
                messagebox.showerror("Error", "El título del capítulo es obligatorio")
                return
                
            if paginas <= 0:
                messagebox.showerror("Error", "La cantidad de páginas debe ser mayor a cero")
                return
                
            nuevo_capitulo = Capitulo(titulo, paginas)
            self.libro_actual.insertar_capitulo(nuevo_capitulo)
            
            self.actualizar_tabla_capitulos()
            self.limpiar_campos_capitulo()
            messagebox.showinfo("Éxito", "Capítulo agregado correctamente")
            
        except ValueError:
            messagebox.showerror("Error", "La cantidad de páginas debe ser un número entero")
    
    def eliminar_libro(self):
        seleccion = self.lista_libros.curselection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un libro para eliminar")
            return
            
        index = seleccion[0]
        libro_a_eliminar = self.libros[index]
        
        confirmacion = messagebox.askyesno(
            "Confirmar", 
            f"¿Está seguro de eliminar el libro '{libro_a_eliminar.titulo}' y todos sus capítulos?"
        )
        
        if confirmacion:
            # Eliminar el libro (se llamará automáticamente al destructor)
            del self.libros[index]
            self.actualizar_lista_libros()
            self.limpiar_campos_libro()
            self.actualizar_tabla_capitulos()
            messagebox.showinfo("Éxito", "Libro eliminado correctamente")
    
    def seleccionar_libro(self, event):
        seleccion = self.lista_libros.curselection()
        if seleccion:
            index = seleccion[0]
            self.libro_actual = self.libros[index]
            
            # Mostrar datos del libro
            self.txt_titulo.delete(0, tk.END)
            self.txt_titulo.insert(0, self.libro_actual.titulo)
            self.txt_autor.delete(0, tk.END)
            self.txt_autor.insert(0, self.libro_actual.autor)
            self.txt_editorial.delete(0, tk.END)
            self.txt_editorial.insert(0, self.libro_actual.editorial)
            self.txt_isbn.delete(0, tk.END)
            self.txt_isbn.insert(0, self.libro_actual.isbn)
            
            # Actualizar tabla de capítulos
            self.actualizar_tabla_capitulos()
    
    def actualizar_lista_libros(self):
        self.lista_libros.delete(0, tk.END)
        for libro in sorted(self.libros, key=lambda x: x.titulo):
            self.lista_libros.insert(tk.END, f"{libro.titulo} - {libro.autor}")
    
    def actualizar_tabla_capitulos(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if self.libro_actual:
            # Mostrar capítulos del libro actual
            for cap in self.libro_actual:
                self.tree.insert("", tk.END, values=(
                    cap.titulo,
                    cap.cantidad_paginas
                ))
    
    def limpiar_campos_libro(self):
        self.txt_titulo.delete(0, tk.END)
        self.txt_autor.delete(0, tk.END)
        self.txt_editorial.delete(0, tk.END)
        self.txt_isbn.delete(0, tk.END)
        self.libro_actual = None
        self.actualizar_tabla_capitulos()
    
    def limpiar_campos_capitulo(self):
        self.txt_titulo_cap.delete(0, tk.END)
        self.txt_paginas_cap.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = LibroApp(root)
    root.geometry("700x600")
    root.mainloop()