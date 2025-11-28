import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional

class Motor:
    def __init__(self, numero_serie: str = "", cilindros: int = 4):
        self._numero_serie = numero_serie
        self._cilindros = cilindros
    
    @property
    def numero_serie(self) -> str:
        return self._numero_serie
    
    @numero_serie.setter
    def numero_serie(self, value: str):
        self._numero_serie = value
    
    @property
    def cilindros(self) -> int:
        return self._cilindros
    
    @cilindros.setter
    def cilindros(self, value: int):
        if value > 0:
            self._cilindros = value
        else:
            raise ValueError("El motor debe tener al menos 1 cilindro")

class Llanta:
    def __init__(self, marca: str = "", modelo: str = "", tamano_pulgadas: int = 16):
        self._marca = marca
        self._modelo = modelo
        self._tamano_pulgadas = tamano_pulgadas
    
    @property
    def marca(self) -> str:
        return self._marca
    
    @marca.setter
    def marca(self, value: str):
        self._marca = value
    
    @property
    def modelo(self) -> str:
        return self._modelo
    
    @modelo.setter
    def modelo(self, value: str):
        self._modelo = value
    
    @property
    def tamano_pulgadas(self) -> int:
        return self._tamano_pulgadas
    
    @tamano_pulgadas.setter
    def tamano_pulgadas(self, value: int):
        if value > 0:
            self._tamano_pulgadas = value
        else:
            raise ValueError("El tamaño de la llanta debe ser positivo")

class Puerta:
    def __init__(self, tipo: str = "delantera"):
        self._tipo = tipo
    
    @property
    def tipo(self) -> str:
        return self._tipo
    
    @tipo.setter
    def tipo(self, value: str):
        self._tipo = value

class Automovil:
    def __init__(self, marca: str = "", anio: int = 2023, modelo: str = ""):
        self._marca = marca
        self._anio = anio
        self._modelo = modelo
        self._motor: Optional[Motor] = None
        self._llantas: List[Llanta] = []
        self._puertas: List[Puerta] = []
    
    @property
    def marca(self) -> str:
        return self._marca
    
    @marca.setter
    def marca(self, value: str):
        self._marca = value
    
    @property
    def anio(self) -> int:
        return self._anio
    
    @anio.setter
    def anio(self, value: int):
        if 1886 <= value <= 2100:
            self._anio = value
        else:
            raise ValueError("Año no válido para un automóvil")
    
    @property
    def modelo(self) -> str:
        return self._modelo
    
    @modelo.setter
    def modelo(self, value: str):
        self._modelo = value
    
    @property
    def motor(self) -> Optional[Motor]:
        return self._motor
    
    @motor.setter
    def motor(self, value: Motor):
        self._motor = value
    
    @property
    def llantas(self) -> List[Llanta]:
        return self._llantas
    
    @property
    def puertas(self) -> List[Puerta]:
        return self._puertas
    
    def agregar_llanta(self, llanta: Llanta):
        if len(self._llantas) < 4:
            self._llantas.append(llanta)
        else:
            raise ValueError("Un automóvil no puede tener más de 4 llantas")
    
    def agregar_puerta(self, puerta: Puerta):
        self._puertas.append(puerta)
    
    def __str__(self) -> str:
        return f"{self.marca} {self.modelo} ({self.anio})"
    
    def __del__(self):
        print(f"Eliminando automóvil {self} y todos sus componentes...")
        self._motor = None
        self._llantas.clear()
        self._puertas.clear()

class AutomovilApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Automóviles")
        self.automovil_actual = None
        self.automoviles: List[Automovil] = []
        
        # Configuración de estilo
        self.root.configure(bg='#f0f0f0')
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        self.style.configure('TButton', font=('Arial', 10))
        self.style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        
        # Frame principal
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Canvas y scrollbar
        self.canvas = tk.Canvas(self.main_frame, bg='#f0f0f0', highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Sección de Automóviles
        self.lbl_autos = ttk.Label(self.scrollable_frame, text="LISTA DE AUTOMÓVILES", style='Header.TLabel')
        self.lbl_autos.pack(pady=(10,5), anchor='w')
        
        self.frame_autos = ttk.Frame(self.scrollable_frame)
        self.frame_autos.pack(fill=tk.X, padx=5, pady=5)
        
        self.lista_autos = tk.Listbox(self.frame_autos, height=6, width=60, font=('Arial', 10))
        self.lista_autos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.lista_autos.bind('<<ListboxSelect>>', self.seleccionar_automovil)
        
        # Panel de información detallada
        self.frame_detalles = ttk.LabelFrame(self.scrollable_frame, text="INFORMACIÓN DETALLADA")
        self.frame_detalles.pack(fill=tk.BOTH, padx=10, pady=10)
        
        # Sección de datos básicos
        self.frame_basicos = ttk.LabelFrame(self.frame_detalles, text="DATOS BÁSICOS")
        self.frame_basicos.pack(fill=tk.X, padx=5, pady=5)
        
        # Crear tabla de datos básicos
        self.tabla_basicos = ttk.Treeview(self.frame_basicos, columns=("Valor"), show="tree", height=3)
        self.tabla_basicos.column("#0", width=100, anchor='w')
        self.tabla_basicos.column("Valor", width=200, anchor='w')
        
        self.tabla_basicos.heading("#0", text="Campo")
        self.tabla_basicos.heading("Valor", text="Valor")
        
        self.tabla_basicos.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos editables
        campos_basicos = [
            ("Marca:", "txt_marca", 20),
            ("Modelo:", "txt_modelo", 20),
            ("Año:", "txt_anio", 10)
        ]
        
        self.frame_edicion = ttk.Frame(self.frame_basicos)
        self.frame_edicion.pack(fill=tk.X, padx=5, pady=5)
        
        for i, (label, attr, width) in enumerate(campos_basicos):
            ttk.Label(self.frame_edicion, text=label).grid(row=i, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(self.frame_edicion, width=width)
            entry.grid(row=i, column=1, sticky='w', pady=2)
            setattr(self, attr, entry)
        
        self.btn_guardar_auto = ttk.Button(
            self.frame_edicion, 
            text="Guardar Automóvil", 
            command=self.guardar_automovil
        )
        self.btn_guardar_auto.grid(row=3, column=1, sticky='e', pady=5)
        
        # Sección de motor
        self.frame_motor = ttk.LabelFrame(self.frame_detalles, text="MOTOR")
        self.frame_motor.pack(fill=tk.X, padx=5, pady=5)
        
        # Tabla de motor
        self.tabla_motor = ttk.Treeview(self.frame_motor, columns=("Valor"), show="tree", height=2)
        self.tabla_motor.column("#0", width=100, anchor='w')
        self.tabla_motor.column("Valor", width=200, anchor='w')
        self.tabla_motor.heading("#0", text="Campo")
        self.tabla_motor.heading("Valor", text="Valor")
        self.tabla_motor.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos editables de motor
        campos_motor = [
            ("N° Serie:", "txt_numero_serie", 25),
            ("Cilindros:", "txt_cilindros", 10)
        ]
        
        self.frame_edicion_motor = ttk.Frame(self.frame_motor)
        self.frame_edicion_motor.pack(fill=tk.X, padx=5, pady=5)
        
        for i, (label, attr, width) in enumerate(campos_motor):
            ttk.Label(self.frame_edicion_motor, text=label).grid(row=i, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(self.frame_edicion_motor, width=width)
            entry.grid(row=i, column=1, sticky='w', pady=2)
            setattr(self, attr, entry)
        
        self.btn_guardar_motor = ttk.Button(
            self.frame_edicion_motor, 
            text="Asignar Motor", 
            command=self.asignar_motor
        )
        self.btn_guardar_motor.grid(row=2, column=1, sticky='e', pady=5)
        
        # Sección de llantas
        self.frame_llantas = ttk.LabelFrame(self.frame_detalles, text="LLANTAS (4 requeridas)")
        self.frame_llantas.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos para agregar llantas
        campos_llanta = [
            ("Marca:", "txt_marca_llanta", 15),
            ("Modelo:", "txt_modelo_llanta", 15),
            ("Tamaño (pulg):", "txt_tamano_llanta", 10)
        ]
        
        self.frame_agregar_llanta = ttk.Frame(self.frame_llantas)
        self.frame_agregar_llanta.pack(fill=tk.X, padx=5, pady=5)
        
        for i, (label, attr, width) in enumerate(campos_llanta):
            ttk.Label(self.frame_agregar_llanta, text=label).grid(row=0, column=i*2, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(self.frame_agregar_llanta, width=width)
            entry.grid(row=0, column=i*2+1, sticky='w', pady=2)
            setattr(self, attr, entry)
        
        self.btn_agregar_llanta = ttk.Button(
            self.frame_agregar_llanta, 
            text="Agregar Llanta", 
            command=self.agregar_llanta
        )
        self.btn_agregar_llanta.grid(row=0, column=6, padx=5, sticky='e')
        
        # Tabla de llantas
        self.tree_llantas = ttk.Treeview(
            self.frame_llantas,
            columns=("Marca", "Modelo", "Tamaño"),
            show="headings",
            height=4
        )
        self.tree_llantas.heading("Marca", text="Marca")
        self.tree_llantas.heading("Modelo", text="Modelo")
        self.tree_llantas.heading("Tamaño", text="Tamaño (pulg)")
        
        for col in ["Marca", "Modelo", "Tamaño"]:
            self.tree_llantas.column(col, width=120, anchor='center')
        
        self.tree_llantas.pack(fill=tk.X, padx=5, pady=5)
        
        # Sección de puertas
        self.frame_puertas = ttk.LabelFrame(self.frame_detalles, text="PUERTAS (mínimo 2)")
        self.frame_puertas.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos para agregar puertas
        self.frame_agregar_puerta = ttk.Frame(self.frame_puertas)
        self.frame_agregar_puerta.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(self.frame_agregar_puerta, text="Tipo:").grid(row=0, column=0, sticky='e', padx=5, pady=2)
        self.cmb_tipo_puerta = ttk.Combobox(
            self.frame_agregar_puerta, 
            values=["Delantera izquierda", "Delantera derecha", 
                   "Trasera izquierda", "Trasera derecha", 
                   "Maletero", "Capó"],
            width=20
        )
        self.cmb_tipo_puerta.grid(row=0, column=1, sticky='w', pady=2)
        self.cmb_tipo_puerta.set("Delantera izquierda")
        
        self.btn_agregar_puerta = ttk.Button(
            self.frame_agregar_puerta, 
            text="Agregar Puerta", 
            command=self.agregar_puerta
        )
        self.btn_agregar_puerta.grid(row=0, column=2, padx=5, sticky='e')
        
        # Tabla de puertas
        self.tree_puertas = ttk.Treeview(
            self.frame_puertas,
            columns=("Tipo",),
            show="headings",
            height=4
        )
        self.tree_puertas.heading("Tipo", text="Tipo")
        self.tree_puertas.column("Tipo", width=200, anchor='center')
        self.tree_puertas.pack(fill=tk.X, padx=5, pady=5)
        
        # Botones de acción
        self.frame_acciones = ttk.Frame(self.scrollable_frame)
        self.frame_acciones.pack(fill=tk.X, padx=10, pady=10)
        
        self.btn_eliminar_auto = ttk.Button(
            self.frame_acciones, 
            text="Eliminar Automóvil Seleccionado", 
            command=self.eliminar_automovil
        )
        self.btn_eliminar_auto.pack(side=tk.RIGHT, padx=5)
        
        self.btn_limpiar = ttk.Button(
            self.frame_acciones, 
            text="Limpiar Formulario", 
            command=self.limpiar_campos_auto
        )
        self.btn_limpiar.pack(side=tk.RIGHT, padx=5)
        
        # Cargar datos de ejemplo
        self.cargar_datos_ejemplo()
    
    def cargar_datos_ejemplo(self):
        auto_ejemplo = Automovil("Toyota", 2023, "Corolla")
        auto_ejemplo.motor = Motor("TOY-ENG-2023-001", 4)
        
        # Agregar 4 llantas
        for _ in range(4):
            auto_ejemplo.agregar_llanta(Llanta("Michelin", "Primacy 4", 17))
        
        # Agregar 4 puertas
        auto_ejemplo.agregar_puerta(Puerta("Delantera izquierda"))
        auto_ejemplo.agregar_puerta(Puerta("Delantera derecha"))
        auto_ejemplo.agregar_puerta(Puerta("Trasera izquierda"))
        auto_ejemplo.agregar_puerta(Puerta("Trasera derecha"))
        
        self.automoviles.append(auto_ejemplo)
        self.actualizar_lista_autos()
        self.seleccionar_automovil_por_indice(0)
    
    def seleccionar_automovil_por_indice(self, index):
        if 0 <= index < len(self.automoviles):
            self.lista_autos.selection_clear(0, tk.END)
            self.lista_autos.selection_set(index)
            self.lista_autos.activate(index)
            self.automovil_actual = self.automoviles[index]
            self.mostrar_datos_automovil()
            self.actualizar_componentes_ui()
    
    def guardar_automovil(self):
        try:
            marca = self.txt_marca.get()
            modelo = self.txt_modelo.get()
            anio = int(self.txt_anio.get())
            
            if not marca or not modelo:
                messagebox.showerror("Error", "Marca y modelo son campos obligatorios")
                return
            
            # Buscar si el automóvil ya existe
            auto_existente = next(
                (a for a in self.automoviles 
                 if a.marca.lower() == marca.lower() and a.modelo.lower() == modelo.lower()), 
                None
            )
            
            if auto_existente:
                # Actualizar automóvil existente
                auto_existente.anio = anio
                messagebox.showinfo("Éxito", "Automóvil actualizado correctamente")
                self.automovil_actual = auto_existente
            else:
                # Crear nuevo automóvil
                nuevo_auto = Automovil(marca, anio, modelo)
                self.automoviles.append(nuevo_auto)
                messagebox.showinfo("Éxito", "Automóvil creado correctamente")
                self.automovil_actual = nuevo_auto
            
            self.actualizar_lista_autos()
            self.actualizar_componentes_ui()
            
        except ValueError as ve:
            messagebox.showerror("Error", f"Dato inválido: {str(ve)}")
    
    def asignar_motor(self):
        if not self.automovil_actual:
            messagebox.showerror("Error", "Primero seleccione o cree un automóvil")
            return
            
        try:
            numero_serie = self.txt_numero_serie.get()
            cilindros = int(self.txt_cilindros.get())
            
            if not numero_serie:
                messagebox.showerror("Error", "El número de serie es obligatorio")
                return
                
            nuevo_motor = Motor(numero_serie, cilindros)
            self.automovil_actual.motor = nuevo_motor
            self.actualizar_tabla_motor()
            messagebox.showinfo("Éxito", "Motor asignado correctamente")
            
        except ValueError as ve:
            messagebox.showerror("Error", f"Dato inválido: {str(ve)}")
    
    def agregar_llanta(self):
        if not self.automovil_actual:
            messagebox.showerror("Error", "Primero seleccione o cree un automóvil")
            return
            
        try:
            marca = self.txt_marca_llanta.get()
            modelo = self.txt_modelo_llanta.get()
            tamano = int(self.txt_tamano_llanta.get())
            
            if not marca or not modelo:
                messagebox.showerror("Error", "Marca y modelo son campos obligatorios")
                return
                
            nueva_llanta = Llanta(marca, modelo, tamano)
            self.automovil_actual.agregar_llanta(nueva_llanta)
            
            self.actualizar_tabla_llantas()
            self.limpiar_campos_llanta()
            messagebox.showinfo("Éxito", "Llanta agregada correctamente")
            
        except ValueError as ve:
            messagebox.showerror("Error", f"Dato inválido: {str(ve)}")
    
    def agregar_puerta(self):
        if not self.automovil_actual:
            messagebox.showerror("Error", "Primero seleccione o cree un automóvil")
            return
            
        try:
            tipo = self.cmb_tipo_puerta.get()
            nueva_puerta = Puerta(tipo)
            self.automovil_actual.agregar_puerta(nueva_puerta)
            
            self.actualizar_tabla_puertas()
            messagebox.showinfo("Éxito", "Puerta agregada correctamente")
            
        except ValueError as ve:
            messagebox.showerror("Error", f"Dato inválido: {str(ve)}")
    
    def eliminar_automovil(self):
        seleccion = self.lista_autos.curselection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un automóvil para eliminar")
            return
            
        index = seleccion[0]
        auto_a_eliminar = self.automoviles[index]
        
        confirmacion = messagebox.askyesno(
            "Confirmar", 
            f"¿Está seguro de eliminar el automóvil '{auto_a_eliminar}' y todos sus componentes?"
        )
        
        if confirmacion:
            del self.automoviles[index]
            self.actualizar_lista_autos()
            self.limpiar_campos_auto()
            self.actualizar_componentes_ui()
            messagebox.showinfo("Éxito", "Automóvil eliminado correctamente")
    
    def seleccionar_automovil(self, event):
        seleccion = self.lista_autos.curselection()
        if seleccion:
            index = seleccion[0]
            self.automovil_actual = self.automoviles[index]
            self.mostrar_datos_automovil()
            self.actualizar_componentes_ui()
    
    def mostrar_datos_automovil(self):
        if not self.automovil_actual:
            return
            
        # Actualizar campos editables
        self.txt_marca.delete(0, tk.END)
        self.txt_marca.insert(0, self.automovil_actual.marca)
        self.txt_modelo.delete(0, tk.END)
        self.txt_modelo.insert(0, self.automovil_actual.modelo)
        self.txt_anio.delete(0, tk.END)
        self.txt_anio.insert(0, str(self.automovil_actual.anio))
        
        # Actualizar tabla de datos básicos
        for item in self.tabla_basicos.get_children():
            self.tabla_basicos.delete(item)
        
        self.tabla_basicos.insert("", tk.END, text="Marca:", values=(self.automovil_actual.marca,))
        self.tabla_basicos.insert("", tk.END, text="Modelo:", values=(self.automovil_actual.modelo,))
        self.tabla_basicos.insert("", tk.END, text="Año:", values=(str(self.automovil_actual.anio),))
        
        # Actualizar campos de motor
        motor = self.automovil_actual.motor
        self.txt_numero_serie.delete(0, tk.END)
        self.txt_cilindros.delete(0, tk.END)
        if motor:
            self.txt_numero_serie.insert(0, motor.numero_serie)
            self.txt_cilindros.insert(0, str(motor.cilindros))
            self.actualizar_tabla_motor()
    
    def actualizar_tabla_motor(self):
        for item in self.tabla_motor.get_children():
            self.tabla_motor.delete(item)
        
        if self.automovil_actual and self.automovil_actual.motor:
            motor = self.automovil_actual.motor
            self.tabla_motor.insert("", tk.END, text="N° Serie:", values=(motor.numero_serie,))
            self.tabla_motor.insert("", tk.END, text="Cilindros:", values=(str(motor.cilindros),))
    
    def actualizar_componentes_ui(self):
        self.actualizar_tabla_llantas()
        self.actualizar_tabla_puertas()
    
    def actualizar_lista_autos(self):
        self.lista_autos.delete(0, tk.END)
        for auto in sorted(self.automoviles, key=lambda x: (x.marca, x.modelo)):
            self.lista_autos.insert(tk.END, str(auto))
    
    def actualizar_tabla_llantas(self):
        for item in self.tree_llantas.get_children():
            self.tree_llantas.delete(item)
        
        if self.automovil_actual:
            for llanta in self.automovil_actual.llantas:
                self.tree_llantas.insert("", tk.END, values=(
                    llanta.marca,
                    llanta.modelo,
                    llanta.tamano_pulgadas
                ))
    
    def actualizar_tabla_puertas(self):
        for item in self.tree_puertas.get_children():
            self.tree_puertas.delete(item)
        
        if self.automovil_actual:
            for puerta in self.automovil_actual.puertas:
                self.tree_puertas.insert("", tk.END, values=(puerta.tipo,))
    
    def limpiar_campos_auto(self):
        self.txt_marca.delete(0, tk.END)
        self.txt_modelo.delete(0, tk.END)
        self.txt_anio.delete(0, tk.END)
        self.txt_numero_serie.delete(0, tk.END)
        self.txt_cilindros.delete(0, tk.END)
        
        for item in self.tabla_basicos.get_children():
            self.tabla_basicos.delete(item)
        
        for item in self.tabla_motor.get_children():
            self.tabla_motor.delete(item)
        
        self.automovil_actual = None
        self.actualizar_componentes_ui()
    
    def limpiar_campos_llanta(self):
        self.txt_marca_llanta.delete(0, tk.END)
        self.txt_modelo_llanta.delete(0, tk.END)
        self.txt_tamano_llanta.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = AutomovilApp(root)
    root.geometry("900x700")
    root.mainloop()