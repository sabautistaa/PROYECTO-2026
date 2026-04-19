import tkinter as tk
from PIL import Image, ImageTk  
import os
import json
import random
import customtkinter as ctk
import tkinter.messagebox

import pygame
pygame.mixer.init()

# base_dir: carpeta donde está este script (contiene `diccionario.json`, `imagen/`, `Audios/`)
base_dir = os.path.dirname(os.path.abspath(__file__))

def cargar_usuarios():
    try:
        with open("usuarios.json", "r", encoding="utf-8") as archivo:
         return json.load(archivo)
    except FileNotFoundError:
        return[]



def validar(username,password):
  usuarios = cargar_usuarios()
  print(usuarios)
  for u in usuarios:
    if u ["username"] == username and u ["password"] == password:
      return u
    else:
      return None

def mostrar_login():

    login_window = ctk.CTkToplevel()
    login_window.title("Iniciar Sesión")
    login_window.geometry("350x320")
    login_window.grab_set()
    #grab_set() es un método que bloquea la interacción con las demás ventanas hasta que la ventana actual se cierre.

    ctk.CTkLabel(
        login_window,
        text="🔐 INICIAR SESIÓN",
        font=("Segoe UI", 18, "bold")
    ).pack(pady=15)

    ctk.CTkLabel(login_window, text="Usuario").pack(pady=5)
    entry_user = ctk.CTkEntry(login_window, width=200)
    entry_user.pack(pady=5)

    ctk.CTkLabel(login_window, text="Contraseña").pack(pady=5)
    entry_pass = ctk.CTkEntry(login_window, show="*", width=200)
    entry_pass.pack(pady=5)

    def intentar_login():
        usuario = entry_user.get()
        password = entry_pass.get()

        usuario_actual = validar(usuario, password)

        if usuario_actual:
            login_window.destroy()
            ventana.deiconify()
            actualizar_interfaz(usuario_actual)
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    ctk.CTkButton(
        login_window,
        text="Ingresar",
        command=intentar_login,
    ).pack(pady=20)

    login_window.protocol("WM_DELETE_WINDOW", ventana.destroy)

    def actualizar_interfaz():
        pass





def resolver_ruta(ruta_json):
    """Resuelve una ruta dada en el JSON a un archivo existente en disco.
    - Acepta rutas absolutas o relativas tal como aparecen en el JSON.
    - Si la ruta no existe, busca por el nombre de fichero dentro de carpetas comunes
      como `Audios` o `imagen` dentro de `base_dir`.
    Devuelve ruta normalizada si existe, o cadena vacía si no se encuentra.
    """
    if not ruta_json:
        return ""

    # normalizar entrada
    ruta_json = ruta_json.strip()

    # si es absoluta y existe, devolverla
    if os.path.isabs(ruta_json) and os.path.exists(ruta_json):
        return os.path.normpath(ruta_json)

    # intentar ruta relativa directa desde base_dir
    posible = os.path.normpath(os.path.join(base_dir, ruta_json))
    if os.path.exists(posible):
        return posible

    # intentar buscar por basename dentro de carpetas comunes
    nombre = os.path.basename(ruta_json)
    carpetas = ["Audios", "audios", "imagen", "Imagen", "image", "Images"]
    for c in carpetas:
        posible = os.path.normpath(os.path.join(base_dir, c, nombre))
        if os.path.exists(posible):
            return posible

    # búsqueda recursiva dentro de base_dir (último recurso)
    for root, _, files in os.walk(base_dir):
        if nombre in files:
            return os.path.normpath(os.path.join(root, nombre))

    return ""

def reproducir_audio(ruta_audio):
    """Reproduce un archivo de audio (wav/ogg/mp3 según soporte)."""
    if not ruta_audio:
        print("No hay ruta de audio.")
        return
    ruta_audio = os.path.normpath(ruta_audio)
    if not os.path.exists(ruta_audio):
        print("Archivo de audio no encontrado:", ruta_audio)
        return
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
    except Exception:
        pass
    try:
        pygame.mixer.music.load(ruta_audio)
        pygame.mixer.music.play()
    except Exception as e:
        print("Error al reproducir audio:", e)




def abrir_animales():
    data = cargar_datos()

    
    lista = data["animales"]
    titulo = "Animales"

    ventana_animales = ctk.CTkToplevel()
    ventana_animales.title(titulo)
    ventana_animales.geometry("950x650")

    ctk.CTkLabel(
        ventana_animales,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
    ventana_animales,
    width=900,
    height=500,
    fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for animal in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        
        ruta_imagen = resolver_ruta(animal.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen) if ruta_imagen else None
            if img is not None:
                img = img.resize((180, 150))
                img_tk = ImageTk.PhotoImage(img)
            else:
                img_tk = None
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

       
        nombres_es = animal.get("espanol", "")
        nombres_ti = animal.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        
        ruta_audio = resolver_ruta(animal.get("audio_en", ""))

        
        btn_audio = ctk.CTkButton(
            tarjeta,
            text=" Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1


def abrir_pregunta_animales():
    """Muestra un diálogo para elegir qué categoría de animales ver."""
    pregunta = ctk.CTkToplevel()
    pregunta.title("Selecciona el tipo de animal")
    pregunta.geometry("360x220")

    ctk.CTkLabel(
        pregunta,
        text="¿Qué tipo de animal deseas ver?",
        font=("Arial", 18, "bold")
    ).pack(pady=12)
    btn_domesticos = ctk.CTkButton(
        pregunta,
        text="Domésticos",
        width=250,
        command=lambda: (pregunta.destroy(), abrir_categoria("domesticos"))
    )
    btn_domesticos.pack(pady=6)

    btn_acuaticos = ctk.CTkButton(
        pregunta,
        text="Acuáticos",
        width=250,
        command=lambda: (pregunta.destroy(), abrir_categoria("acuaticos"))
    )
    btn_acuaticos.pack(pady=6)


def abrir_categoria(tipo):
    """Abre la ventana de animales filtrada por `tipo` (domesticos/acuaticos)."""
    data = cargar_datos()

    if tipo == "domesticos":
        # Intenta claves comunes en el JSON y vuelve a 'animales' si no existe
        lista = data.get("animales_domesticos") or data.get("animales") or []
        titulo = "Animales domésticos"
    elif tipo == "acuaticos":
        lista = data.get("animales_acuaticos") or []
        titulo = "Animales acuáticos"
    else:
        lista = data.get("animales") or []
        titulo = "Animales"

    ventana_animales = ctk.CTkToplevel()
    ventana_animales.title(titulo)
    ventana_animales.geometry("950x650")

    ctk.CTkLabel(
        ventana_animales,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_animales,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for animal in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = resolver_ruta(animal.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen) if ruta_imagen else None
            if img is not None:
                img = img.resize((180, 150))
                img_tk = ImageTk.PhotoImage(img)
            else:
                img_tk = None
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres
        nombres_es = animal.get("espanol", "")
        nombres_ti = animal.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # Ruta de audio (resuelta por resolver_ruta)
        ruta_audio = resolver_ruta(animal.get("audio_en", ""))

        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1




#profe aleja.
def cargar_datos():
    """Carga y devuelve el JSON `diccionario.json` desde `base_dir`.

    Se añadió en lugar de los bloques comentados para mantener la función disponible.
    """
    ruta_json = os.path.join(base_dir, "diccionario.json")
    try:
        with open(ruta_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Error al cargar JSON:", e)
        return {}

def abrir_frutas():
    data = cargar_datos()

    
    lista = data["frutas"]
    titulo = "Frutas"

    ventana_frutas = ctk.CTkToplevel()
    ventana_frutas.title(titulo)
    ventana_frutas.geometry("950x650")

    ctk.CTkLabel(
        ventana_frutas,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
    ventana_frutas,
    width=900,
    height=500,
    fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for fruta in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir, fruta.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres
        nombres_es = fruta.get("espanol", "")
        nombres_ti = fruta.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # Ruta de audio (manejando si en JSON la ruta es absoluta o relativa)
        ruta_audio_json = fruta.get("audio_en", "")  # o "audio_es" según quieras
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # Botón de reproducir debajo del nombre
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1



def abrir_colores():
    data = cargar_datos()
    
    lista = data["colores"]
    titulo = "Colores"

    ventana_colores = ctk.CTkToplevel()
    ventana_colores.title(titulo)
    ventana_colores.geometry("950x650")

    ctk.CTkLabel(
        ventana_colores,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_colores,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for color in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir, color.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres
        nombres_es = color.get("espanol", "")
        nombres_ti = color.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # --- RUTA DE AUDIO (CORREGIDO) ---
        ruta_audio_json = color.get("audio_en", "")
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # --- BOTÓN DE REPRODUCCIÓN (CORREGIDO) ---
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)   # ← ESTO ERA EL ERROR
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1

def abrir_Partes_del_cuerpo():
    data = cargar_datos()
    
    lista = data["Partes_del_cuerpo"]
    titulo = "Partes del cuerpo"

    ventana_Partes_del_cuerpo = ctk.CTkToplevel()
    ventana_Partes_del_cuerpo.title(titulo)
    ventana_Partes_del_cuerpo.geometry("950x650")

    ctk.CTkLabel(
        ventana_Partes_del_cuerpo,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_Partes_del_cuerpo,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for Partes_del_cuerpo in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir, Partes_del_cuerpo.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres
        nombres_es = Partes_del_cuerpo.get("espanol", "")
        nombres_ti = Partes_del_cuerpo.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # --- RUTA DE AUDIO (CORREGIDO) ---
        ruta_audio_json = Partes_del_cuerpo.get("audio_en", "")
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # --- BOTÓN DE REPRODUCCIÓN (CORREGIDO) ---
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)   # ← ESTO ERA EL ERROR
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1

def abrir_Numeros():
    data = cargar_datos()
    
    lista = data["Numeros"]
    titulo = "Numeros"

    ventana_Numeros= ctk.CTkToplevel()
    ventana_Numeros.title(titulo)
    ventana_Numeros.geometry("950x650")

    ctk.CTkLabel(
        ventana_Numeros,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_Numeros,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for Numero in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir, Numero.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres
        nombres_es = Numero.get("espanol", "")
        nombres_ti = Numero.get("tikuna", "")
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # --- RUTA DE AUDIO (CORREGIDO) ---
        ruta_audio_json = Numero.get("audio_en", "")
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # --- BOTÓN DE REPRODUCCIÓN (CORREGIDO) ---
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)   # ← ESTO ERA EL ERROR
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1

def abrir_Presentación():
    data = cargar_datos()
    
    lista = data["Presentación"]
    titulo = "Presentación"

    ventana_Presentación= ctk.CTkToplevel()
    ventana_Presentación.title(titulo)
    ventana_Presentación.geometry("950x650")

    ctk.CTkLabel(
        ventana_Presentación,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_Presentación,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for saludos in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir,saludos.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres - CORREGIDO
        nombres_es = saludos.get("tikuna", "")
        nombres_ti = saludos.get("espanol", "")
        
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # --- RUTA DE AUDIO (CORREGIDO) ---
        ruta_audio_json = saludos.get("audio_en", "")
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # --- BOTÓN DE REPRODUCCIÓN (CORREGIDO) ---
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1


def abrir_juego():
    """Versión compacta del mini-juego integrada en la ventana principal."""
    data = cargar_datos()
    palabras = []
    for it in data.get("colores", []):
        es = it.get("espanol", "").strip()
        ti = it.get("tikuna", "").strip()
        if es and ti:
            palabras.append((es, ti))
    if not palabras:
        top = ctk.CTkToplevel()
        ctk.CTkLabel(top, text="No hay palabras para el juego.").pack(padx=20, pady=20)
        return

    top = ctk.CTkToplevel()
    top.title("Mini-juego")
    top.geometry("420x260")

    score = {"pts": 0, "r": 0, "max": 5}

    lbl_word = ctk.CTkLabel(top, text="", font=("Arial", 20, "bold"))
    lbl_word.pack(pady=12)
    entry = ctk.CTkEntry(top, width=200)
    entry.pack()
    lbl_result = ctk.CTkLabel(top, text="")
    lbl_result.pack(pady=8)
    lbl_score = ctk.CTkLabel(top, text="Puntaje: 0")
    lbl_score.pack()

    def siguiente():
        if score["r"] >= score["max"]:
            lbl_word.configure(text="Juego terminado")
            entry.configure(state="disabled")
            return
        score["r"] += 1
        esp, tik = random.choice(palabras)
        top.current = (esp, tik)
        lbl_word.configure(text=f"Traduce: {esp}")
        lbl_result.configure(text="")
        entry.delete(0, "end")

    def verificar():
        resp = entry.get().strip().lower()
        correcta = top.current[1].lower()
        if resp == correcta:
            score["pts"] += 1
            lbl_result.configure(text="✔️ Correcto", text_color="green")
        else:
            lbl_result.configure(text=f"❌ Era: {correcta}", text_color="red")
        lbl_score.configure(text=f"Puntaje: {score['pts']}")
        top.after(800, siguiente)

    btn_resp = ctk.CTkButton(top, text="Responder", command=verificar)
    btn_resp.pack(pady=6)

    siguiente()

def abrir_saludos():
    data = cargar_datos()
    
    lista = data["saludos"]
    titulo = "saludos"

    ventana_saludos= ctk.CTkToplevel()
    ventana_saludos.title(titulo)
    ventana_saludos.geometry("950x650")

    ctk.CTkLabel(
        ventana_saludos,
        text=titulo,
        font=("Arial", 32, "bold")
    ).pack(pady=20)

    scroll_frame = ctk.CTkScrollableFrame(
        ventana_saludos,
        width=900,
        height=500,
        fg_color="White"
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    col = 0
    fila = 0
    for saludo in lista:

        tarjeta = ctk.CTkFrame(scroll_frame, fg_color="#F3F3F3", corner_radius=10)
        tarjeta.grid(row=fila, column=col, padx=20, pady=15)

        # Imagen
        ruta_imagen = os.path.join(base_dir,saludo.get("imagen", ""))
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((180, 150))
            img_tk = ImageTk.PhotoImage(img)
        except Exception:
            img_tk = None

        lbl_img = tk.Label(tarjeta, image=img_tk)
        lbl_img.img = img_tk
        lbl_img.pack()

        # Nombres - CORREGIDO
        nombres_es = saludo.get("tikuna", "")
        nombres_ti = saludo.get("espanol", "")
        
        ctk.CTkLabel(
            tarjeta,
            text=f"{nombres_es}\n{nombres_ti}",
            font=("Arial", 16, "bold"),
            text_color="black"
        ).pack(pady=5)

        # --- RUTA DE AUDIO (CORREGIDO) ---
        ruta_audio_json = saludo.get("audio_en", "")
        if ruta_audio_json:
            if os.path.isabs(ruta_audio_json):
                ruta_audio = ruta_audio_json
            else:
                ruta_audio = os.path.join(base_dir, ruta_audio_json)
            ruta_audio = os.path.normpath(ruta_audio)
        else:
            ruta_audio = ""

        # --- BOTÓN DE REPRODUCCIÓN (CORREGIDO) ---
        btn_audio = ctk.CTkButton(
            tarjeta,
            text="🔊 Reproducir audio",
            width=180,
            command=lambda r=ruta_audio: reproducir_audio(r)
        )
        btn_audio.pack(pady=5)

        col += 1
        if col == 4:
            col = 0
            fila += 1

ventana = tk.Tk()

ventana. title("Buata Na Taee")

ventana.geometry("500x400")

ventana.resizable(False,False)

ruta_fondo = os.path.join(base_dir, "image.png")

try:
    fondo = Image.open(ruta_fondo)
    fondo = fondo.resize((500, 400))
    bg_image = ImageTk.PhotoImage(fondo)

    label_fondo = tk.Label(ventana, image=bg_image)
    label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
except:
    ventana.configure(bg= "#D5A9DF")

titulo = tk.Label(
    ventana,
    text = "Buata Na Taee",
    font = ("Comic Sans MS", 42, "bold"),
    fg = "white",
    bg = "#F6B26B"
)
titulo.place(relx=0.5, rely=0.27, anchor="center")

btn_saludos = tk.Button(
    ventana, 
    text= "saludos",
    font =("Arial", 11, "bold"),
    bg = "#47C2CF", fg="black",
    width = 22, height=2,
    command=abrir_saludos
)
btn_saludos.place(relx=0.23, rely=0.10, anchor="center")

btn_Partes_del_cuerpo= tk.Button(
    ventana,
    text="Partes del cuerpo",
    font=("Arial",12,"bold"),
    bg="#47C2CF",fg="black",
    relief="flat",
    width=15, height=2,
    command= abrir_Partes_del_cuerpo
)
btn_Partes_del_cuerpo.place(relx=0.78, rely=0.10, anchor="center")


btn_colores = tk.Button(
    ventana,
    text="Colores",
    font=("Arial", 12, "bold"),
    bg="#47C2BF", fg="black",
    relief="flat",
    width=11, height=2,
    command= abrir_colores
)
btn_colores.place(relx=0.25, rely=0.45, anchor="center")

btn_juegos= tk.Button(
    ventana, 
    text="Juegos",
    font=("Arial", 12, "bold"),
    bg="#47C2BF",fg="black",
    relief="flat",
    width=11, height=2,
    command=lambda: abrir_juego()
)
btn_juegos.place(relx=0.50, rely=0.45, anchor="center" )


btn_frutas= tk.Button(
    ventana,
    text="Frutas",
    font=("Arial", 12, "bold"),
    bg="#47C2BF", fg="black",
    relief="flat",
    width=11,height=2,
    command=abrir_frutas
)
btn_frutas.place(relx=0.75, rely=0.45, anchor="center")


btn_numeros= tk.Button(
    ventana,
    text="Numeros",
    font=("Arial", 11, "bold"),
    bg= "#47C2BF", fg="black",
    relief="flat",
    width=15, 
    height=2,
    command=abrir_Numeros
)
btn_numeros.place(relx=0.20, rely=0.85, anchor="center")

btn_Presentación= tk.Button(
    ventana,
    text="Presentación",
    font=("Arial", 11, "bold"),
    bg= "#47C2BF", fg="black",
    relief="flat",
    width=11, height=2,
    command=abrir_Presentación
)
btn_Presentación.place(relx=0.50, rely=0.85, anchor="center")


btn_animales= tk.Button(
    ventana, 
    text="Animales",
    font=("Arial", 11, "bold"),
    bg="#47C2BF", fg="black",
    relief="flat",
    width=15, height=2,
    command=abrir_pregunta_animales
)
btn_animales.place(relx=0.80, rely=0.85, anchor="center")

mostrar_login()
ventana.mainloop()