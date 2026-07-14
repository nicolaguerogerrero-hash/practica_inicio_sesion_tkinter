import tkinter as tk
import os
from dotenv import load_dotenv
load_dotenv()


def capturar_credenciales():
    usuario = entrada_usuario.get()
    contraseña = entrada_contraseña.get()

    return usuario, contraseña

def validar_credenciales(usuario, contraseña):
    usuario_correcto = os.getenv("APP_USER")
    contraseña_correcta = os.getenv("APP_PASSWORD")

    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        return True
    else:
        return False


def mostrar_mensaje():
    usuario, contraseña = capturar_credenciales()

    if validar_credenciales(usuario, contraseña):
        mensaje.config(text="Acceso correcto", fg="green")
    else:
        mensaje.config(text="Usuario o contraseña incorrectos", fg="red")

ventana = tk.Tk()
ventana.title("Inicio de Sesion")
ventana.geometry ("400x350")

tk.Label(ventana, text="Usuario").pack(pady=5)

entrada_usuario = tk.Entry(ventana)
entrada_usuario.pack()

tk.Label(ventana, text="Contraseña").pack(pady=5)

entrada_contraseña = tk.Entry(ventana, show="*")
entrada_contraseña.pack()

boton = tk.Button(ventana, text="Iniciar sesión", command=mostrar_mensaje)
boton.pack(pady=15)

mensaje = tk.Label(ventana, text="")
mensaje.pack()

ventana.mainloop()