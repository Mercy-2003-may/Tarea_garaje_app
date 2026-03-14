# ui/app_tkinter.py

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from modelos.vehiculo import Vehiculo
from servicios.garaje_servicio import GarajeServicio


class AppTkinter:

    def __init__(self, root):

        self.root = root
        self.root.title("Sistema de Gestión de Garaje")
        self.root.geometry("500x400")

        self.garaje = GarajeServicio()

        # ---------- FORMULARIO ----------

        frame_form = tk.Frame(root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Placa").grid(row=0, column=0, padx=5, pady=5)
        self.entry_placa = tk.Entry(frame_form)
        self.entry_placa.grid(row=0, column=1)

        tk.Label(frame_form, text="Marca").grid(row=1, column=0, padx=5, pady=5)
        self.entry_marca = tk.Entry(frame_form)
        self.entry_marca.grid(row=1, column=1)

        tk.Label(frame_form, text="Propietario").grid(row=2, column=0, padx=5, pady=5)
        self.entry_propietario = tk.Entry(frame_form)
        self.entry_propietario.grid(row=2, column=1)

        # ---------- BOTONES ----------

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Agregar Vehículo", command=self.agregar_vehiculo).grid(row=0, column=0, padx=10)
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar_campos).grid(row=0, column=1, padx=10)

        # ---------- TABLA ----------

        columnas = ("placa", "marca", "propietario")

        self.tabla = ttk.Treeview(root, columns=columnas, show="headings")

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.pack(pady=20, fill="x")

    # --------------------------------------------------

    def agregar_vehiculo(self):

        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_propietario.get()

        if placa == "" or marca == "" or propietario == "":
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        vehiculo = Vehiculo(placa, marca, propietario)

        self.garaje.agregar_vehiculo(vehiculo)

        self.actualizar_tabla()

        self.limpiar_campos()

    # --------------------------------------------------

    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for v in self.garaje.obtener_vehiculos():
            self.tabla.insert("", "end", values=(v.placa, v.marca, v.propietario))

    # --------------------------------------------------

    def limpiar_campos(self):

        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)