

import tkinter as tk
import random
import os
from PIL import Image, ImageTk  # Necesario para cargar imágenes

# Diccionarios por idioma y nivel (SOLO 2 IDIOMAS)
diccionarios = {
    "tikuna/español": {
        "Fácil": {
            "loro": "weru",
            "perro": "airu",
            "hola(saludo)": "numae",
            "adios(despedida)": "nuama",
            "vaca": "woka"
        },
        "Medio": {
            "cabeeelo": "nayae",
            "lengua": "konu",
            "labio": "nabera",
            "nariz": "narau",
            "canoa": "ngue"
        },
        "Difícil": {
            "Buenos dias profesor": "Numae pa profechuru ",
            "Hasta luego hermano": "Nuama pa chauéne",
            "Buenos dias hermana": "Numae pa chauéyaf",
            "Hasta luego hermana": "Nuama pa chaueya",
            "Dios te bendiga": "Tupana kuetü weme"
        }
    },
    "español/tikuna": {
        "Fácil": {
            "gato": "chat",
            "perro": "chien",
            "casa": "maison",
            "libro": "livre",
            "pescado": "choni"
        },
        "Medio": {
            "árbol": "arbre",
            "cielo": "ciel",
            "amigo": "ami",
            "comida": "nourriture",
            "familia": "famille"
        },
        "Difícil": {
            "esperanza": "espérance",
            "orgullo": "fierté",
            "naturaleza": "nature",
            "historia": "histoire",
            "sinceridad": "sincérité"
        }
    }
}


class JuegoTraductor:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Mini-juego de Traducción")
        self.ventana.geometry("500x400")
        self.ventana.resizable(False, False)

        # ============================
        # FONDO DE IMAGEN
        # ============================
        base_dir = os.path.dirname(os.path.abspath(__file__))
        ruta_fondo = os.path.join(base_dir, "image.png")

        try:
            fondo = Image.open(ruta_fondo)
            fondo = fondo.resize((500, 400))
            self.bg_image = ImageTk.PhotoImage(fondo)

            label_fondo = tk.Label(ventana, image=self.bg_image)
            label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            ventana.configure(bg="#D5A9DF")

        # Variables
        self.puntaje = 0
        self.ronda = 0
        self.max_rondas = 5

        # Menú de idioma (solo 2 opciones)
        self.idioma_var = tk.StringVar(value="tikuna/español")
        tk.Label(ventana, text="Selecciona idioma:", font=("Arial", 12), bg="#47C2BF").pack()
        tk.OptionMenu(ventana, self.idioma_var, "tikuna/español", "español/tikuna").pack()

        # Menú dificultad
        self.dif_var = tk.StringVar(value="Fácil")
        tk.Label(ventana, text="Selecciona dificultad:", font=("Arial", 12), bg="#47C2BF").pack()
        
        tk.OptionMenu(ventana, self.dif_var, "Fácil", "Medio", "Difícil", ).pack()

        tk.Button(ventana, text="Comenzar juego", command=self.iniciar).pack(pady=10)

        self.texto_palabra = tk.Label(ventana, text="", font=("Arial", 18), bg="#47C2BF")
        self.texto_palabra.pack(pady=20)

        self.entrada = tk.Entry(ventana, font=("Arial", 14))
        self.entrada.pack()

        tk.Button(ventana, text="Responder", command=self.verificar).pack(pady=10)

        self.resultado = tk.Label(ventana, text="", font=("Arial", 12), bg="#47C2BF")
        self.resultado.pack()

        self.marcador = tk.Label(ventana, text="Puntaje: 0", font=("Arial", 12), bg="#47C2BF")
        self.marcador.pack(pady=10)

    def iniciar(self):
        self.puntaje = 0
        self.ronda = 0
        self.siguiente_palabra()

    def siguiente_palabra(self):
        idioma = self.idioma_var.get()
        nivel = self.dif_var.get()

        self.palabras = diccionarios[idioma][nivel]
        self.palabra_actual = random.choice(list(self.palabras.keys()))

        self.texto_palabra.config(text=f"Traduce: {self.palabra_actual}")
        self.resultado.config(text="")
        self.entrada.delete(0, tk.END)

        self.ronda += 1

    def verificar(self):
        respuesta = self.entrada.get().strip().lower()
        correcta = self.palabras[self.palabra_actual].lower()

        if respuesta == correcta:
            self.puntaje += 1
            self.resultado.config(text="✔️ ¡Correcto!", fg="green")
        else:
            self.resultado.config(text=f"❌ Incorrecto. Era: {correcta}", fg="red")

        self.marcador.config(text=f"Puntaje: {self.puntaje}")

        if self.ronda < self.max_rondas:
            self.ventana.after(1000, self.siguiente_palabra)
        else:
            self.texto_palabra.config(text="🎉 ¡Juego terminado!")
            self.resultado.config(text=f"Puntaje final: {self.puntaje}/{self.max_rondas}")


# Ventana principal
ventana = tk.Tk()
juego = JuegoTraductor(ventana)
ventana.mainloop()






print("🌍 Bienvenido a la Aventura tikuna")
print("🇬🇧 Primer destino: Inglaterra")


print("\n🇮🇹 Llegaste a el amazonas. ¿Cómo saludas por la mañana?")

print("a) moeuchi\nb) numae\nc) nuama")
respuesta = input("Tu respuesta: ").lower()

if respuesta == "b" or respuesta == "numae":
    print("✅ ¡Corretto! Sigues avanzando.")
else:
    print("❌ Incorrecto. La respuesta correcta era 'numae'.")

print("***********************************************")

print("¿quieres pescar en el? (rio/mar/desierto/oceano)")
direccion = input("Elige una dirección: ")

if direccion == "rio":
    print("¡Avanzas hacia el rio!")
elif direccion == "mar":
    print("los tikunas no pescan en el mar. Intenta de nuevo.")
else:
    print("Te perdiste... ¡Vuelve a intentarlo!")

print("***********************************************")

print("estas de camino al rio y miras a algunos animales ")
print("danta-naku", "boruga-nga", "guara-chigu")
# Lista de palabras para practicar
palabras = ["danta", "boruga", "guara"]
traducciones = ["naku", "nga", "chigu"]

print("Escribe la traducción en tikuna:")

# Usamos for para preguntar cada palabra
for i in range(len(palabras)):
    respuesta = input(f"{palabras[i]} → ").lower()
    if respuesta == traducciones[i]:
        print("✅ ¡Correcto!")
    else:
        print(f"❌ Incorrecto. Era '{traducciones[i]}'")

print("***********************************************")

def resolver_acertijo(respuesta):
    if respuesta.lower() == "fuego":
        return True
    else:
        return False


print("\naparece el yacuruna!!! y  te hace una pregunta para que puedas pasar:")
print("yacuruna : Si me alimentas, vivo. Si me das agua, muero. ¿Qué soy?")

respuesta = input("Tu respuesta: ")

if resolver_acertijo(respuesta):
    print("¡Correcto! Puedes continuar.")
else:
    print("Respuesta incorrecta. Inténtalo de nuevo.")

print("******************************************")
print("pensemos en algunos animales")
print(" danta- naku,armadillo- iku,jaguar- ai,Puerco de monte -nguu")
print("cerrillo ngawu,venado kowu,boruga nga,guara chigú,tintin puwí,boa yoi")
print("choruco- ome,Perro- airu,gato- michi ,gallina- Ota,pescado- choni")


palabra = input("Traduce al tikuna la palabra 'gato': ").lower()

if palabra == "michi":
    print("✅ ¡Correcto! Avanzas al siguiente destino.")
else:
    print("❌ Incorrecto. La respuesta correcta era 'michi'.")

print("*************************************************")

print("\nlo has hecho muy bien  .")

respuesta = input("Completa la frase: nu_ae livre. ").lower()

if respuesta == "m":
    print("✅ ¡!  palabra: 'numae-hola' .Continúas tu viaje.")
else:
    print("❌ Incorrecto. La respuesta era 'm'.")

print("Espero que este programa, te haya ayudado a aprender un poco del lenguaje tikuna  ")

print("Nos vemos , nuama/adios ")