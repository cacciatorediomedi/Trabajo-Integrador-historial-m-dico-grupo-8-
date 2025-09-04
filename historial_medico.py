
import sqlite3
import tkinter as tk
from tkinter import messagebox


conn = sqlite3.connect("historial_medico.db")
cursor = conn.cursor()


def agregar_paciente():
    nombre = entry_nombre.get()
    apellido = entry_apellido.get()
    dni = entry_dni.get()
    fecha_nacimiento = entry_nacimiento.get()
    if nombre and apellido and dni and fecha_nacimiento:
        cursor.execute("INSERT INTO Pacientes (nombre, apellido, dni, fecha_nacimiento) VALUES (?, ?, ?, ?)",
                       (nombre, apellido, dni, fecha_nacimiento))
        conn.commit()
        messagebox.showinfo("Éxito", "Paciente agregado correctamente")
        entry_nombre.delete(0, tk.END)
        entry_apellido.delete(0, tk.END)
        entry_dni.delete(0, tk.END)
        entry_nacimiento.delete(0, tk.END)
    else:
        messagebox.showwarning("Error", "Complete todos los campos del paciente")

def agregar_visita():
    id_paciente = entry_idpaciente.get()
    fecha = entry_fecha.get()
    motivo = entry_motivo.get()
    diagnostico = entry_diagnostico.get()
    if id_paciente and fecha and motivo and diagnostico:
        cursor.execute("INSERT INTO VisitasMedicas (id_paciente, fecha_visita, motivo, diagnostico) VALUES (?, ?, ?, ?)",
                       (id_paciente, fecha, motivo, diagnostico))
        conn.commit()
        messagebox.showinfo("Éxito", "Visita agregada correctamente")
        entry_idpaciente.delete(0, tk.END)
        entry_fecha.delete(0, tk.END)
        entry_motivo.delete(0, tk.END)
        entry_diagnostico.delete(0, tk.END)
    else:
        messagebox.showwarning("Error", "Complete todos los campos de la visita")

def mostrar_historial():
    cursor.execute("""
    SELECT p.id_paciente, p.nombre, p.apellido, v.fecha_visita, v.motivo, v.diagnostico
    FROM Pacientes p
    INNER JOIN VisitasMedicas v
    ON p.id_paciente = v.id_paciente
    """)
    resultados = cursor.fetchall()
    if resultados:
        texto = ""
        for r in resultados:
            texto += f"Paciente {r[0]}: {r[1]} {r[2]} | {r[3]} | {r[4]} | {r[5]}\n"
        messagebox.showinfo("Historial Médico", texto)
    else:
        messagebox.showinfo("Historial Médico", "No hay registros")


root = tk.Tk()
root.title("Historial Médico - Grupo 8")


tk.Label(root, text="Alta de Pacientes", font=("Arial", 12, "bold")).pack(pady=5)

frame_pac = tk.Frame(root)
frame_pac.pack()

tk.Label(frame_pac, text="Nombre:").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_pac)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_pac, text="Apellido:").grid(row=1, column=0)
entry_apellido = tk.Entry(frame_pac)
entry_apellido.grid(row=1, column=1)

tk.Label(frame_pac, text="DNI:").grid(row=2, column=0)
entry_dni = tk.Entry(frame_pac)
entry_dni.grid(row=2, column=1)

tk.Label(frame_pac, text="Fecha Nacimiento (YYYY-MM-DD):").grid(row=3, column=0)
entry_nacimiento = tk.Entry(frame_pac)
entry_nacimiento.grid(row=3, column=1)

btn_paciente = tk.Button(frame_pac, text="Agregar Paciente", command=agregar_paciente)
btn_paciente.grid(row=4, column=0, columnspan=2, pady=5)


tk.Label(root, text="Alta de Visitas Médicas", font=("Arial", 12, "bold")).pack(pady=5)

frame_vis = tk.Frame(root)
frame_vis.pack()

tk.Label(frame_vis, text="ID Paciente:").grid(row=0, column=0)
entry_idpaciente = tk.Entry(frame_vis)
entry_idpaciente.grid(row=0, column=1)

tk.Label(frame_vis, text="Fecha Visita (YYYY-MM-DD):").grid(row=1, column=0)
entry_fecha = tk.Entry(frame_vis)
entry_fecha.grid(row=1, column=1)

tk.Label(frame_vis, text="Motivo:").grid(row=2, column=0)
entry_motivo = tk.Entry(frame_vis)
entry_motivo.grid(row=2, column=1)

tk.Label(frame_vis, text="Diagnóstico:").grid(row=3, column=0)
entry_diagnostico = tk.Entry(frame_vis)
entry_diagnostico.grid(row=3, column=1)

btn_visita = tk.Button(frame_vis, text="Agregar Visita", command=agregar_visita)
btn_visita.grid(row=4, column=0, columnspan=2, pady=5)


btn_historial = tk.Button(root, text="Mostrar Historial Médico (JOIN)", command=mostrar_historial, bg="lightblue")
btn_historial.pack(pady=10)

root.mainloop()
