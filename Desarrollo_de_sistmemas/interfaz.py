import customtkinter as ctk
import psycopg2
from tkinter import messagebox, ttk
from datetime import datetime
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class DatabaseManager:
    """Clase para manejar todas las operaciones de base de datos"""
    def __init__(self):
        self.connection = None
        
    def connect(self):
        try:
            self.connection = psycopg2.connect(
                host="localhost",
                database="Clinica",
                user="postgres",
                password="FLORES67"
            )
            return True
        except Exception as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la base de datos:\n{str(e)}")
            return False
            
    def disconnect(self):
        if self.connection:
            self.connection.close()
            
    def execute_query(self, query, params=None, fetch=True):
        try:
            if not self.connection or self.connection.closed:
                if not self.connect():
                    raise Exception("No se pudo establecer conexión con la base de datos")
                
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            
            if fetch:
                if "SELECT" in query.upper():
                    result = cursor.fetchall()
                    columns = [desc[0] for desc in cursor.description]
                    return result, columns
                elif "INSERT" in query.upper() or "UPDATE" in query.upper():
                    self.connection.commit()
                    if cursor.description:  
                        result = cursor.fetchall()
                        columns = [desc[0] for desc in cursor.description]
                        return result, columns
                    return cursor.rowcount
            else:
                self.connection.commit()
                return True
                
        except Exception as e:
            self.connection.rollback()
            raise e
        finally:
            if 'cursor' in locals():
                cursor.close()

class SistemaClinico(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.menu_buttons = {}  
        self.current_view = None
        self.setup_ui()
        self.load_initial_data()
        
    def setup_ui(self):
        """Configura la interfaz de usuario principal"""
        self.title("🏥 Sistema Clínico Avanzado")
        self.geometry("1200x750")
        self.minsize(1000, 650)
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        o6
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(5, weight=1)
        
        # Logo y título
        ctk.CTkLabel(self.sidebar, text="Sistema Clínico", 
                    font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Botones del menú
        menu_items = [
            ("👥 Pacientes", self.show_patients),
            ("👨‍⚕️ Médicos", self.show_doctors),
            ("📚 Especialidades", self.show_specialties),
            ("📅 Consultas", self.show_appointments)
        ]
        
        for i, (text, command) in enumerate(menu_items, start=1):
            btn = ctk.CTkButton(
                self.sidebar, 
                text=text, 
                command=lambda cmd=command, txt=text: self.handle_menu_click(cmd, txt),
                font=ctk.CTkFont(size=14), 
                height=40,
                fg_color="transparent",
                text_color=("gray10", "gray90")
            )
            btn.grid(row=i, column=0, padx=20, pady=10, sticky="ew")
            self.menu_buttons[text] = btn  # Almacenar referencia al botón
        
        # Área principal
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)
        
        # Barra de estado
        self.status_bar = ctk.CTkLabel(self, text="Conectado a la base de datos", 
                                      font=ctk.CTkFont(size=12), anchor="w")
        self.status_bar.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=5)
        
    def handle_menu_click(self, command, button_text):
        """Maneja el clic en los botones del menú, cambiando su apariencia"""
        # Restablecer todos los botones a su estado normal
        for text, btn in self.menu_buttons.items():
            btn.configure(fg_color="transparent", text_color=("gray10", "gray90"))
        
        # Resaltar el botón seleccionado
        self.menu_buttons[button_text].configure(
            fg_color="#3B8ED0",  # Color azul de CustomTkinter
            text_color="white"
        )
        
        # Ejecutar la función asociada al botón
        command()
        
    def load_initial_data(self):
        """Carga datos iniciales necesarios para la aplicación"""
        if not self.db.connect():
            self.after(100, self.destroy)
            return
            
        try:
            data, _ = self.db.execute_query("SELECT 1 FROM pacientes LIMIT 1")
            if not data:
                messagebox.showwarning("Advertencia", "La tabla pacientes está vacía")
            self.status_bar.configure(text="Conectado a la base de datos - Sistema listo")
        except Exception as e:
            messagebox.showerror("Error", f"Error al verificar la tabla pacientes:\n{str(e)}")
            self.after(100, self.destroy)
            
    def clear_main_frame(self):
        """Limpia el frame principal"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
    def show_patients(self):
        """Muestra la vista de pacientes ordenados por ID"""
        self.current_view = "patients"
        self.clear_main_frame()
        
        main_frame = ctk.CTkFrame(self.main_frame)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=5, pady=(0, 10))
        
        ctk.CTkLabel(header_frame, text="👥 Lista de Pacientes", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(side="left")
        
        ctk.CTkButton(header_frame, text="➕ Nuevo Paciente", 
                     command=self.show_new_patient,
                     width=150, height=35).pack(side="right")
        
        self.table_scroll = ctk.CTkScrollableFrame(main_frame)
        self.table_scroll.pack(fill="both", expand=True)
        
        self.load_patients()

    def load_patients(self):
        for widget in self.table_scroll.winfo_children():
            widget.destroy()
        
        try:
            query = """
            SELECT idpacientes, ci, nombre, apellido, 
                   fecha_nacimiento, telefono, email, direccion
            FROM pacientes 
            ORDER BY idpacientes
            """
            data, columns = self.db.execute_query(query)
        
            if not data:
                ctk.CTkLabel(self.table_scroll, text="No hay pacientes registrados",
                            font=ctk.CTkFont(size=14)).pack(pady=20)
                return

            headers = ["ID", "CI", "Nombre", "Apellido", "Fecha Naci.", 
                    "Teléfono", "Email", "Dirección"]
            col_widths = [60, 100, 120, 120, 100, 100, 150, 200]
        
            for col_idx, (col_name, width) in enumerate(zip(headers, col_widths)):
                header = ctk.CTkLabel(
                    self.table_scroll,
                    text=col_name,
                    font=ctk.CTkFont(weight="bold"),
                    width=width,
                    height=30,
                    corner_radius=5,
                    fg_color="#3B8ED0",
                    text_color="white"
                )
                header.grid(row=0, column=col_idx, padx=2, pady=(0, 5), sticky="ew")
        
            for row_idx, row in enumerate(data, start=1):
                for col_idx, (value, width) in enumerate(zip(row, col_widths)):
                    if col_idx == 4 and value:
                        value = value.strftime("%d/%m/%Y")
                    value = str(value) if value is not None else "-"
                
                    cell = ctk.CTkLabel(
                        self.table_scroll,
                        text=value,
                        width=width,
                        height=30,
                        anchor="w",
                        padx=10,
                        fg_color="#F5F5F5" if row_idx % 2 == 0 else "#FFFFFF"
                    )
                    cell.grid(
                        row=row_idx, column=col_idx,
                        padx=2, pady=2, sticky="ew"
                    )

        except Exception as e:
            error_msg = f"Error al cargar pacientes:\n{str(e)}\n\n"
            error_msg += f"Consulta ejecutada:\n{query}"
        
            error_label = ctk.CTkLabel(
                self.table_scroll,
                text=error_msg,
                font=ctk.CTkFont(size=12),
                text_color="red",
                justify="left"
            )
            error_label.pack(pady=20)

    def show_new_patient(self):
        self.clear_main_frame()
        
        form_frame = ctk.CTkFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True, padx=20, pady=20, anchor="n")
        
        ctk.CTkLabel(form_frame, text="📝 Registrar Nuevo Paciente", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(0, 20))
        
        fields = [
            ("Nombre*", "entry", "nombre"),
            ("Apellido*", "entry", "apellido"),
            ("CI* (8 dígitos)", "entry", "ci"),
            ("Fecha Nacimiento* (DD/MM/AAAA)", "entry", "fecha_nacimiento"),
            ("Teléfono (opcional)", "entry", "telefono"),
            ("Email (opcional)", "entry", "email"),
            ("Dirección (opcional)", "entry", "direccion")
        ]
        
        self.patient_entries = {}
        for label, field_type, field_name in fields:
            ctk.CTkLabel(form_frame, text=label).pack()
            
            if field_type == "entry":
                entry = ctk.CTkEntry(form_frame, width=300)
                entry.pack(pady=(0, 15))
                self.patient_entries[field_name] = entry
        
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Guardar", command=self.save_patient,
                     width=120).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Cancelar", command=self.show_patients,
                     width=120, fg_color="gray").pack(side="left", padx=10)

    def save_patient(self):
        try:
            data = {k: v.get().strip() for k, v in self.patient_entries.items()}
            
            required = ["nombre", "apellido", "ci", "fecha_nacimiento"]
            for field in required:
                if not data[field]:
                    messagebox.showwarning("Validación", f"El campo {field.capitalize()} es obligatorio")
                    return
            
            if not data["ci"].isdigit() or len(data["ci"]) != 8:
                messagebox.showwarning("Validación", "El CI debe tener 8 dígitos numéricos")
                return
            
            ci_exists, _ = self.db.execute_query(
                "SELECT 1 FROM pacientes WHERE ci = %s", 
                (data["ci"],)
            )
            if ci_exists:
                messagebox.showwarning("Validación", "El CI ingresado ya está registrado")
                return
            
            try:
                fecha_nac = datetime.strptime(data["fecha_nacimiento"], "%d/%m/%Y").date()
            except ValueError:
                messagebox.showwarning("Validación", "Formato de fecha inválido. Use DD/MM/AAAA")
                return
            
            if data["email"] and "@" not in data["email"]:
                messagebox.showwarning("Validación", "Ingrese un email válido")
                return
            
            self.db.execute_query("""
                INSERT INTO pacientes 
                (nombre, apellido, ci, fecha_nacimiento, telefono, email, direccion)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                data["nombre"],
                data["apellido"],
                data["ci"],
                fecha_nac,
                data["telefono"] if data["telefono"] else None,
                data["email"] if data["email"] else None,
                data["direccion"] if data["direccion"] else None
            ), fetch=False)
            
            messagebox.showinfo("Éxito", "Paciente registrado correctamente")
            self.show_patients()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar el paciente:\n{str(e)}")

    def show_doctors(self):
        self.current_view = "doctors"
        self.clear_main_frame()
        
        main_frame = ctk.CTkFrame(self.main_frame)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=5, pady=(0, 10))
        
        ctk.CTkLabel(header_frame, text="👨‍⚕️ Lista de Médicos", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(side="left")
        
        ctk.CTkButton(header_frame, text="➕ Nuevo Médico", 
                     command=self.show_new_doctor,
                     width=150, height=35).pack(side="right")
        
        self.table_scroll = ctk.CTkScrollableFrame(main_frame)
        self.table_scroll.pack(fill="both", expand=True)
        
        try:
            query = """
            SELECT m.nombre, m.apellido, m.numero_colegiado, m.telefono, m.email,
                   STRING_AGG(e.nombre, ', ') AS especialidades
            FROM medicos m
            LEFT JOIN medico_especialidad me ON m.idmedicos = me.medicos_idmedicos
            LEFT JOIN especialidad e ON me.especialidad_idespecialidad = e.idespecialidad
            GROUP BY m.idmedicos, m.nombre, m.apellido, m.numero_colegiado, m.telefono, m.email
            ORDER BY m.nombre
            """
            data, columns = self.db.execute_query(query)
        
            if not data:
                ctk.CTkLabel(self.table_scroll, text="No hay médicos registrados",
                            font=ctk.CTkFont(size=14)).pack(pady=20)
                return

            headers = ["Nombre", "Apellido", "N° Colegiado", "Teléfono", "Email", "Especialidades"]
            col_widths = [120, 120, 120, 120, 200, 200]
        
            for col_idx, (col_name, width) in enumerate(zip(headers, col_widths)):
                header = ctk.CTkLabel(
                    self.table_scroll,
                    text=col_name,
                    font=ctk.CTkFont(weight="bold"),
                    width=width,
                    height=30,
                    corner_radius=5,
                    fg_color="#3B8ED0",
                    text_color="white"
                )
                header.grid(row=0, column=col_idx, padx=2, pady=(0, 5), sticky="ew")
        
            for row_idx, row in enumerate(data, start=1):
                for col_idx, (value, width) in enumerate(zip(row, col_widths)):
                    value = str(value) if value is not None else "-"
                
                    cell = ctk.CTkLabel(
                        self.table_scroll,
                        text=value,
                        width=width,
                        height=30,
                        anchor="w",
                        padx=10,
                        fg_color="#F5F5F5" if row_idx % 2 == 0 else "#FFFFFF"
                    )
                    cell.grid(
                        row=row_idx, column=col_idx,
                        padx=2, pady=2, sticky="ew"
                    )

        except Exception as e:
            error_msg = f"Error al cargar médicos:\n{str(e)}\n\n"
            error_msg += f"Consulta ejecutada:\n{query}"
        
            error_label = ctk.CTkLabel(
                self.table_scroll,
                text=error_msg,
                font=ctk.CTkFont(size=12),
                text_color="red",
                justify="left"
            )
            error_label.pack(pady=20)

    def show_new_doctor(self):
        self.clear_main_frame()
        
        form_frame = ctk.CTkFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True, padx=20, pady=20, anchor="n")
        
        ctk.CTkLabel(form_frame, text="📝 Registrar Nuevo Médico", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(0, 20))
        
        try:
            especialidades, _ = self.db.execute_query("SELECT idespecialidad, nombre FROM especialidad ORDER BY nombre")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las especialidades:\n{str(e)}")
            self.show_doctors()
            return
        
        fields = [
            ("Nombre*", "entry", "nombre"),
            ("Apellido*", "entry", "apellido"),
            ("Número de Colegiado*", "entry", "numero_colegiado"),
            ("Teléfono", "entry", "telefono"),
            ("Email", "entry", "email"),
            ("Especialidades", "multiselect", "especialidades", [e[1] for e in especialidades])
        ]
        
        self.doctor_entries = {}
        for label, field_type, field_name, *extra in fields:
            ctk.CTkLabel(form_frame, text=label).pack()
            
            if field_type == "entry":
                entry = ctk.CTkEntry(form_frame, width=300)
                entry.pack(pady=(0, 15))
                self.doctor_entries[field_name] = entry
            elif field_type == "multiselect":
                option = ctk.CTkOptionMenu(form_frame, values=extra[0], width=300)
                option.pack(pady=(0, 15))
                self.doctor_entries[field_name] = option
        
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Guardar", command=self.save_doctor,
                     width=120).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Cancelar", command=self.show_doctors,
                     width=120, fg_color="gray").pack(side="left", padx=10)

    def save_doctor(self):
        try:
            data = {k: v.get().strip() if hasattr(v, 'get') else v for k, v in self.doctor_entries.items()}
            
            required = ["nombre", "apellido", "numero_colegiado"]
            for field in required:
                if not data[field]:
                    messagebox.showwarning("Validación", f"El campo {field.capitalize()} es obligatorio")
                    return
            
            if data["email"] and "@" not in data["email"]:
                messagebox.showwarning("Validación", "Ingrese un email válido")
                return
            
            result = self.db.execute_query("""
                INSERT INTO medicos 
                (nombre, apellido, numero_colegiado, telefono, email)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING idmedicos
            """, (
                data["nombre"],
                data["apellido"],
                data["numero_colegiado"],
                data["telefono"] if data["telefono"] else None,
                data["email"] if data["email"] else None
            ), fetch=True)
            
            if not result:
                raise Exception("No se pudo obtener el ID del médico insertado")
            
            medico_id = result[0][0][0]
            
            messagebox.showinfo("Éxito", "Médico registrado correctamente")
            self.show_doctors()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar el médico:\n{str(e)}")

    def show_specialties(self):
        self.current_view = "specialties"
        self.clear_main_frame()
        
        main_frame = ctk.CTkFrame(self.main_frame)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=5, pady=(0, 10))
        
        ctk.CTkLabel(header_frame, text="📚 Especialidades Médicas", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(side="left")
        
        ctk.CTkButton(header_frame, text="➕ Nueva Especialidad", 
                     command=self.show_new_specialty,
                     width=150, height=35).pack(side="right")
        
        self.table_scroll = ctk.CTkScrollableFrame(main_frame)
        self.table_scroll.pack(fill="both", expand=True)
        
        try:
            query = """
            SELECT nombre, descripcion 
            FROM especialidad 
            ORDER BY nombre
            """
            data, columns = self.db.execute_query(query)
        
            if not data:
                ctk.CTkLabel(self.table_scroll, text="No hay especialidades registradas",
                            font=ctk.CTkFont(size=14)).pack(pady=20)
                return

            headers = ["Nombre", "Descripción"]
            col_widths = [200, 500]
        
            for col_idx, (col_name, width) in enumerate(zip(headers, col_widths)):
                header = ctk.CTkLabel(
                    self.table_scroll,
                    text=col_name,
                    font=ctk.CTkFont(weight="bold"),
                    width=width,
                    height=30,
                    corner_radius=5,
                    fg_color="#3B8ED0",
                    text_color="white"
                )
                header.grid(row=0, column=col_idx, padx=2, pady=(0, 5), sticky="ew")
        
            for row_idx, row in enumerate(data, start=1):
                for col_idx, (value, width) in enumerate(zip(row, col_widths)):
                    value = str(value) if value is not None else "-"
                
                    cell = ctk.CTkLabel(
                        self.table_scroll,
                        text=value,
                        width=width,
                        height=30,
                        anchor="w",
                        padx=10,
                        fg_color="#F5F5F5" if row_idx % 2 == 0 else "#FFFFFF"
                    )
                    cell.grid(
                        row=row_idx, column=col_idx,
                        padx=2, pady=2, sticky="ew"
                    )

        except Exception as e:
            error_msg = f"Error al cargar especialidades:\n{str(e)}\n\n"
            error_msg += f"Consulta ejecutada:\n{query}"
        
            error_label = ctk.CTkLabel(
                self.table_scroll,
                text=error_msg,
                font=ctk.CTkFont(size=12),
                text_color="red",
                justify="left"
            )
            error_label.pack(pady=20)

    def show_new_specialty(self):
        self.clear_main_frame()
        
        form_frame = ctk.CTkFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True, padx=20, pady=20, anchor="n")
        
        ctk.CTkLabel(form_frame, text="📝 Registrar Nueva Especialidad", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(0, 20))
        
        fields = [
            ("Nombre*", "entry", "nombre"),
            ("Descripción", "text", "descripcion")
        ]
        
        self.specialty_entries = {}
        for label, field_type, field_name in fields:
            ctk.CTkLabel(form_frame, text=label).pack()
            
            if field_type == "entry":
                entry = ctk.CTkEntry(form_frame, width=300)
                entry.pack(pady=(0, 15))
                self.specialty_entries[field_name] = entry
            elif field_type == "text":
                text = ctk.CTkTextbox(form_frame, width=300, height=80)
                text.pack(pady=(0, 15))
                self.specialty_entries[field_name] = text
        
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Guardar", command=self.save_specialty,
                     width=120).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Cancelar", command=self.show_specialties,
                     width=120, fg_color="gray").pack(side="left", padx=10)

    def save_specialty(self):
        try:
            nombre = self.specialty_entries["nombre"].get().strip()
            descripcion = self.specialty_entries["descripcion"].get("1.0", "end-1c").strip()
            
            if not nombre:
                messagebox.showwarning("Validación", "El nombre de la especialidad es obligatorio")
                return
            
            self.db.execute_query("""
                INSERT INTO especialidad (nombre, descripcion)
                VALUES (%s, %s)
            """, (
                nombre,
                descripcion if descripcion else None
            ), fetch=False)
            
            messagebox.showinfo("Éxito", "Especialidad registrada correctamente")
            self.show_specialties()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar la especialidad:\n{str(e)}")

    def show_appointments(self):
        self.current_view = "appointments"
        self.clear_main_frame()
        
        main_frame = ctk.CTkFrame(self.main_frame)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=5, pady=(0, 10))
        
        ctk.CTkLabel(header_frame, text="📅 Historial de Consultas", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(side="left")
        
        ctk.CTkButton(header_frame, text="➕ Nueva Consulta", 
                     command=self.show_new_appointment,
                     width=150, height=35).pack(side="right")
        
        # Usamos CTkScrollableFrame para las consultas, igual que en pacientes
        self.table_scroll = ctk.CTkScrollableFrame(main_frame, orientation="horizontal")
        self.table_scroll.pack(fill="both", expand=True)
        
        # Frame interior para la tabla
        table_frame = ctk.CTkFrame(self.table_scroll)
        table_frame.pack(fill="both", expand=True)
        
        try:
            query = """
            SELECT c.idconsultas, 
                   p.nombre || ' ' || p.apellido AS paciente,
                   m.nombre || ' ' || m.apellido AS medico,
                   c.fecha_hora,
                   c.diagnostico,
                   hm.sintomas,
                   r.medicamento,
                   r.dosis,
                   r.instrucciones,
                   r.frecuencia,
                   r.duracion
            FROM consultas c
            JOIN pacientes p ON c.pacientes_idpacientes = p.idpacientes
            JOIN medicos m ON c.medicos_idmedicos = m.idmedicos
            LEFT JOIN historial_medico hm ON c.idconsultas = hm.idconsultas
            LEFT JOIN receta r ON c.recetas_idrecetas = r.idreceta
            ORDER BY c.idconsultas ASC
            LIMIT 100
            """
            data, columns = self.db.execute_query(query)
        
            if not data:
                ctk.CTkLabel(table_frame, text="No hay consultas registradas",
                            font=ctk.CTkFont(size=14)).pack(pady=20)
                return

            headers = ["ID", "Paciente", "Médico", "Fecha/Hora", "Diagnóstico", "Síntomas", 
                      "Medicamento", "Dosis", "Instrucciones", "Frecuencia", "Duración"]
            col_widths = [60, 150, 150, 120, 150, 150, 120, 80, 150, 100, 80]
            
            # Crear encabezados
            for col_idx, (col_name, width) in enumerate(zip(headers, col_widths)):
                header = ctk.CTkLabel(
                    table_frame,
                    text=col_name,
                    font=ctk.CTkFont(weight="bold"),
                    width=width,
                    height=30,
                    corner_radius=5,
                    fg_color="#3B8ED0",
                    text_color="white"
                )
                header.grid(row=0, column=col_idx, padx=2, pady=(0, 5), sticky="ew")
        
            # Crear filas de datos
            for row_idx, row in enumerate(data, start=1):
                for col_idx, (value, width) in enumerate(zip(row, col_widths)):
                    if col_idx == 3 and value:  # Formatear fecha/hora
                        value = value.strftime("%d/%m/%Y %H:%M")
                    value = str(value) if value is not None else "-"
                    
                    # Truncar texto largo para mejor visualización
                    if isinstance(value, str) and len(value) > 20 and col_idx not in [0, 3, 7, 10]:
                        value = value[:20] + "..."
                
                    cell = ctk.CTkLabel(
                        table_frame,
                        text=value,
                        width=width,
                        height=30,
                        anchor="w",
                        padx=10,
                        fg_color="#F5F5F5" if row_idx % 2 == 0 else "#FFFFFF"
                    )
                    cell.grid(
                        row=row_idx, column=col_idx,
                        padx=2, pady=2, sticky="ew"
                    )

        except Exception as e:
            error_msg = f"Error al cargar consultas:\n{str(e)}\n\n"
            error_msg += f"Consulta ejecutada:\n{query}"
        
            error_label = ctk.CTkLabel(
                table_frame,
                text=error_msg,
                font=ctk.CTkFont(size=12),
                text_color="red",
                justify="left"
            )
            error_label.pack(pady=20)

    def show_new_appointment(self):
        self.clear_main_frame()
        
        form_frame = ctk.CTkFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True, padx=20, pady=20, anchor="n")
        
        ctk.CTkLabel(form_frame, text="📝 Registrar Nueva Consulta", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(0, 20))
        
        try:
            pacientes, _ = self.db.execute_query("SELECT idpacientes, nombre || ' ' || apellido FROM pacientes ORDER BY nombre")
            medicos, _ = self.db.execute_query("SELECT idmedicos, nombre || ' ' || apellido FROM medicos ORDER BY nombre")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los datos necesarios:\n{str(e)}")
            self.show_appointments()
            return
        
        self.pacientes_options = {f"{nombre} (ID: {id})": id for id, nombre in pacientes}
        self.medicos_options = {f"{nombre} (ID: {id})": id for id, nombre in medicos}
        
        fields = [
            ("Paciente*", "option", "paciente", list(self.pacientes_options.keys())),
            ("Médico*", "option", "medico", list(self.medicos_options.keys())),
            ("Fecha y Hora* (DD/MM/AAAA HH:MM)", "entry", "fecha_hora"),
            ("Diagnóstico", "text", "diagnostico"),
            ("Síntomas", "text", "sintomas"),
            ("Medicamento", "entry", "medicamento"),
            ("Dosis", "entry", "dosis"),
            ("Instrucciones", "text", "instrucciones"),
            ("Frecuencia", "entry", "frecuencia"),
            ("Duración", "entry", "duracion")
        ]
        
        self.appointment_entries = {}
        for label, field_type, field_name, *extra in fields:
            ctk.CTkLabel(form_frame, text=label).pack()
            
            if field_type == "entry":
                entry = ctk.CTkEntry(form_frame, width=300)
                entry.pack(pady=(0, 15))
                self.appointment_entries[field_name] = entry
            elif field_type == "option":
                option = ctk.CTkOptionMenu(form_frame, values=extra[0], width=300)
                option.pack(pady=(0, 15))
                self.appointment_entries[field_name] = option
            elif field_type == "text":
                text = ctk.CTkTextbox(form_frame, width=300, height=80)
                text.pack(pady=(0, 15))
                self.appointment_entries[field_name] = text
        
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Guardar", command=self.save_appointment,
                     width=120).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Cancelar", command=self.show_appointments,
                     width=120, fg_color="gray").pack(side="left", padx=10)

    def save_appointment(self):
        try:
            paciente_text = self.appointment_entries["paciente"].get()
            medico_text = self.appointment_entries["medico"].get()
            fecha_hora = self.appointment_entries["fecha_hora"].get().strip()
            
            if not paciente_text or not medico_text or not fecha_hora:
                messagebox.showwarning("Validación", "Los campos con * son obligatorios")
                return
            
            paciente_id = self.pacientes_options[paciente_text]
            medico_id = self.medicos_options[medico_text]
            
            try:
                fecha_hora_dt = datetime.strptime(fecha_hora, "%d/%m/%Y %H:%M")
            except ValueError:
                messagebox.showwarning("Validación", "Formato de fecha/hora inválido. Use DD/MM/AAAA HH:MM")
                return
            
            # Obtener datos de los campos de texto
            diagnostico = self.appointment_entries["diagnostico"].get("1.0", "end-1c").strip()
            sintomas = self.appointment_entries["sintomas"].get("1.0", "end-1c").strip()
            
            # Obtener datos de la receta
            medicamento = self.appointment_entries["medicamento"].get().strip()
            dosis = self.appointment_entries["dosis"].get().strip()
            instrucciones = self.appointment_entries["instrucciones"].get("1.0", "end-1c").strip()
            frecuencia = self.appointment_entries["frecuencia"].get().strip()
            duracion = self.appointment_entries["duracion"].get().strip()
            
            # Primero insertar la receta si hay datos de medicamento
            receta_id = None
            if medicamento:
                receta_result = self.db.execute_query("""
                    INSERT INTO receta 
                    (fecha, medicamento, dosis, instrucciones, frecuencia, duracion)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    RETURNING idreceta
                """, (
                    fecha_hora_dt.date(),
                    medicamento,
                    dosis,
                    instrucciones,
                    frecuencia,
                    duracion
                ), fetch=True)
                
                if not receta_result:
                    raise Exception("No se pudo obtener el ID de la receta insertada")
                
                receta_id = receta_result[0][0][0]
            
            # Insertar la consulta
            consulta_result = self.db.execute_query("""
                INSERT INTO consultas 
                (pacientes_idpacientes, medicos_idmedicos, recetas_idrecetas, fecha_hora, diagnostico)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING idconsultas
            """, (
                paciente_id,
                medico_id,
                receta_id,
                fecha_hora_dt,
                diagnostico if diagnostico else None
            ), fetch=True)
            
            if not consulta_result:
                raise Exception("No se pudo obtener el ID de la consulta insertada")
            
            consulta_id = consulta_result[0][0][0]
            
            # Insertar en el historial médico si hay síntomas
            if sintomas:
                self.db.execute_query("""
                    INSERT INTO historial_medico 
                    (pacientes_idpacientes, fecha, diagnostico, sintomas, idconsultas)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    paciente_id,
                    fecha_hora_dt.date(),
                    diagnostico if diagnostico else None,
                    sintomas,
                    consulta_id
                ), fetch=False)
            
            messagebox.showinfo("Éxito", "Consulta registrada correctamente")
            self.show_appointments()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar la consulta:\n{str(e)}")
            
    def on_closing(self):
        self.db.disconnect()
        self.destroy()

if __name__ == "__main__":
    app = SistemaClinico()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()