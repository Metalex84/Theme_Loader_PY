"""
Script que carga un fichero de configuración oculto (.theme.conf)
y aplica una combinación de colores para mostrar texto en pantalla.
El usuario puede cambiar el color principal de texto desde el menú
o editar .theme.conf externamente; los cambios se recargan en cada acción.
"""

import configparser
import os
import subprocess
import sys

# Nombre del fichero oculto de configuración
NOMBRE_CONFIG = ".theme.conf"

# Colores disponibles (en orden para el menú)
LISTA_COLORES = ["negro", "rojo", "verde", "amarillo", "azul", "magenta", "cyan", "blanco"]

# Temas predefinidos (skins)
# Cada tema define: colores de texto, colores de fondo y opciones
TEMAS = {
    "oscuro": {
        "colores": {
            "titulo": "cyan", "subtitulo": "amarillo", "texto": "blanco",
            "exito": "verde", "error": "rojo", "aviso": "magenta", "resaltado": "azul",
        },
        "fondo": {"titulo": "negro", "resaltado": "blanco"},
        "opciones": {"negrita": "si", "borde": "si", "caracter_borde": "="},
    },
    "claro": {
        "colores": {
            "titulo": "azul", "subtitulo": "magenta", "texto": "negro",
            "exito": "verde", "error": "rojo", "aviso": "amarillo", "resaltado": "cyan",
        },
        "fondo": {"titulo": "blanco", "resaltado": "cyan"},
        "opciones": {"negrita": "si", "borde": "si", "caracter_borde": "-"},
    },
    "oceano": {
        "colores": {
            "titulo": "blanco", "subtitulo": "cyan", "texto": "cyan",
            "exito": "verde", "error": "rojo", "aviso": "amarillo", "resaltado": "blanco",
        },
        "fondo": {"titulo": "azul", "resaltado": "azul"},
        "opciones": {"negrita": "si", "borde": "si", "caracter_borde": "~"},
    },
    "bosque": {
        "colores": {
            "titulo": "amarillo", "subtitulo": "verde", "texto": "verde",
            "exito": "cyan", "error": "rojo", "aviso": "amarillo", "resaltado": "blanco",
        },
        "fondo": {"titulo": "negro", "resaltado": "verde"},
        "opciones": {"negrita": "si", "borde": "si", "caracter_borde": "#"},
    },
    "fuego": {
        "colores": {
            "titulo": "amarillo", "subtitulo": "rojo", "texto": "amarillo",
            "exito": "verde", "error": "magenta", "aviso": "blanco", "resaltado": "rojo",
        },
        "fondo": {"titulo": "rojo", "resaltado": "amarillo"},
        "opciones": {"negrita": "si", "borde": "si", "caracter_borde": "*"},
    },
    "minimalista": {
        "colores": {
            "titulo": "blanco", "subtitulo": "blanco", "texto": "blanco",
            "exito": "verde", "error": "rojo", "aviso": "amarillo", "resaltado": "blanco",
        },
        "fondo": {},
        "opciones": {"negrita": "no", "borde": "no", "caracter_borde": ""},
    },
}

LISTA_TEMAS = list(TEMAS.keys())

# Códigos ANSI para colores de texto
COLORES_TEXTO = {
    "negro":    "\033[30m",
    "rojo":     "\033[31m",
    "verde":    "\033[32m",
    "amarillo": "\033[33m",
    "azul":     "\033[34m",
    "magenta":  "\033[35m",
    "cyan":     "\033[36m",
    "blanco":   "\033[37m",
}

# Códigos ANSI para colores de fondo
COLORES_FONDO = {
    "negro":    "\033[40m",
    "rojo":     "\033[41m",
    "verde":    "\033[42m",
    "amarillo": "\033[43m",
    "azul":     "\033[44m",
    "magenta":  "\033[45m",
    "cyan":     "\033[46m",
    "blanco":   "\033[47m",
}

NEGRITA = "\033[1m"
RESET = "\033[0m"


def habilitar_ansi_windows():
    """Habilita los códigos ANSI en la consola de Windows."""
    if os.name == "nt":
        os.system("")  # Truco para activar ANSI en Windows 10+


def ocultar_fichero_windows(ruta):
    """Establece el atributo 'oculto' en Windows para el fichero indicado."""
    if os.name == "nt" and os.path.exists(ruta):
        subprocess.run(["attrib", "+H", ruta],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def desocultar_fichero_windows(ruta):
    """Quita el atributo 'oculto' en Windows para poder escribir en el fichero."""
    if os.name == "nt" and os.path.exists(ruta):
        subprocess.run(["attrib", "-H", ruta],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def crear_config_por_defecto(ruta, nombre_tema="oscuro"):
    """Crea el fichero .theme.conf con los valores del tema indicado."""
    config = configparser.ConfigParser()
    tema = TEMAS.get(nombre_tema, TEMAS["oscuro"])
    config["tema"] = {"activo": nombre_tema}
    config["colores"] = tema["colores"]
    config["fondo"] = tema["fondo"]
    config["opciones"] = tema["opciones"]
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("# Colores disponibles: negro, rojo, verde, amarillo, "
                "azul, magenta, cyan, blanco\n")
        f.write(f"# Temas disponibles: {', '.join(LISTA_TEMAS)}\n")
        config.write(f)
    ocultar_fichero_windows(ruta)


def cargar_configuracion(ruta_fichero):
    """Carga y devuelve la configuración desde el fichero .conf."""
    if not os.path.exists(ruta_fichero):
        print(f"  Fichero no encontrado. Creando '{NOMBRE_CONFIG}' con valores por defecto...")
        crear_config_por_defecto(ruta_fichero)

    config = configparser.ConfigParser()
    config.read(ruta_fichero, encoding="utf-8")
    return config


def guardar_configuracion(config, ruta_fichero):
    """Guarda la configuración actual en el fichero .conf."""
    desocultar_fichero_windows(ruta_fichero)
    with open(ruta_fichero, "w", encoding="utf-8") as f:
        f.write("# Colores disponibles: negro, rojo, verde, amarillo, "
                "azul, magenta, cyan, blanco\n")
        f.write(f"# Temas disponibles: {', '.join(LISTA_TEMAS)}\n")
        config.write(f)
    ocultar_fichero_windows(ruta_fichero)


def obtener_color_texto(config, tipo):
    """Obtiene el código ANSI de color de texto para un tipo dado."""
    nombre_color = config.get("colores", tipo, fallback="blanco")
    return COLORES_TEXTO.get(nombre_color, COLORES_TEXTO["blanco"])


def obtener_color_fondo(config, tipo):
    """Obtiene el código ANSI de color de fondo para un tipo dado."""
    nombre_color = config.get("fondo", tipo, fallback=None)
    if nombre_color and nombre_color in COLORES_FONDO:
        return COLORES_FONDO[nombre_color]
    return ""


def formato(config, tipo, texto):
    """Aplica color y formato a un texto según el tipo y la configuración."""
    color = obtener_color_texto(config, tipo)
    fondo = obtener_color_fondo(config, tipo)
    negrita = ""
    if config.get("opciones", "negrita", fallback="no") == "si":
        negrita = NEGRITA
    return f"{negrita}{fondo}{color}{texto}{RESET}"


def mostrar_borde(config, longitud=50):
    """Muestra una línea decorativa si la opción está activada."""
    if config.get("opciones", "borde", fallback="no") == "si":
        caracter = config.get("opciones", "caracter_borde", fallback="=")
        color = obtener_color_texto(config, "subtitulo")
        print(f"{color}{caracter * longitud}{RESET}")


def demostrar_tema(config):
    """Muestra una demostración del tema cargado con distintos tipos de texto."""
    ancho = 50

    print()
    mostrar_borde(config, ancho)
    print(formato(config, "titulo", "  DEMOSTRACIÓN DEL TEMA DE COLORES"))
    mostrar_borde(config, ancho)
    print()

    print(formato(config, "subtitulo", ">> Subtítulo de sección"))
    print()

    print(formato(config, "texto", "   Este es un texto normal con el color"))
    print(formato(config, "texto", "   definido en la configuración."))
    print()

    print(formato(config, "exito", "   [OK] Operación completada con éxito."))
    print(formato(config, "error", "   [ERROR] Ha ocurrido un fallo inesperado."))
    print(formato(config, "aviso", "   [AVISO] Revisa la configuración del sistema."))
    print()

    print(formato(config, "resaltado", "   Texto resaltado con color especial."))
    print()
    mostrar_borde(config, ancho)
    print()


def mostrar_configuracion_actual(config):
    """Muestra un resumen de la configuración cargada."""
    print(formato(config, "subtitulo", f">> Configuración actual ({NOMBRE_CONFIG}):"))
    print()
    for seccion in config.sections():
        print(formato(config, "titulo", f"   [{seccion}]"))
        for clave, valor in config.items(seccion):
            print(formato(config, "texto", f"     {clave} = {valor}"))
    print()


def obtener_tema_activo(config):
    """Devuelve el nombre del tema activo o 'personalizado' si se ha editado."""
    return config.get("tema", "activo", fallback="personalizado")


def aplicar_tema(config, nombre_tema, ruta_config):
    """Aplica un tema predefinido: actualiza config en memoria y guarda en disco."""
    tema = TEMAS[nombre_tema]
    # Asegurar que existe la sección [tema]
    if not config.has_section("tema"):
        config.add_section("tema")
    config.set("tema", "activo", nombre_tema)
    # Actualizar colores
    for clave, valor in tema["colores"].items():
        config.set("colores", clave, valor)
    # Actualizar fondo (limpiar claves anteriores y poner las del tema)
    if config.has_section("fondo"):
        config.remove_section("fondo")
    config.add_section("fondo")
    for clave, valor in tema["fondo"].items():
        config.set("fondo", clave, valor)
    # Actualizar opciones
    for clave, valor in tema["opciones"].items():
        config.set("opciones", clave, valor)
    guardar_configuracion(config, ruta_config)


def cambiar_tema(config, ruta_config):
    """Permite al usuario elegir un tema predefinido."""
    tema_actual = obtener_tema_activo(config)
    print()
    print(formato(config, "subtitulo", ">> Selecciona un tema:"))
    print()
    for i, nombre in enumerate(LISTA_TEMAS, start=1):
        marca = " <" if nombre == tema_actual else ""
        # Mostrar cada tema con su color de título como vista previa
        color_prev = COLORES_TEXTO.get(TEMAS[nombre]["colores"]["titulo"], "")
        print(f"{color_prev}{NEGRITA}  {i}. {nombre.capitalize()}{marca}{RESET}")
    print()

    try:
        opcion = int(input(f"  Elige un tema (1-{len(LISTA_TEMAS)}): "))
        if 1 <= opcion <= len(LISTA_TEMAS):
            nombre_elegido = LISTA_TEMAS[opcion - 1]
            aplicar_tema(config, nombre_elegido, ruta_config)
            print(f"\n  Tema cambiado a '{nombre_elegido.capitalize()}'.")
        else:
            print("\n  Opción fuera de rango.")
    except ValueError:
        print("\n  Entrada no válida.")


def cambiar_color_texto(config, ruta_config):
    """Permite al usuario elegir un nuevo color principal de texto."""
    print()
    print(formato(config, "subtitulo", ">> Selecciona el nuevo color principal de texto:"))
    print()
    for i, color in enumerate(LISTA_COLORES, start=1):
        muestra = COLORES_TEXTO[color] + NEGRITA + f"  {i}. {color}" + RESET
        print(muestra)
    print()

    try:
        opcion = int(input("  Elige un número (1-8): "))
        if 1 <= opcion <= len(LISTA_COLORES):
            nuevo_color = LISTA_COLORES[opcion - 1]
            config.set("colores", "texto", nuevo_color)
            # Al cambiar un color individual, el tema pasa a "personalizado"
            if not config.has_section("tema"):
                config.add_section("tema")
            config.set("tema", "activo", "personalizado")
            guardar_configuracion(config, ruta_config)
            print(f"\n  Color principal de texto cambiado a '{nuevo_color}'.")
        else:
            print("\n  Opción fuera de rango.")
    except ValueError:
        print("\n  Entrada no válida.")


def mostrar_menu(config):
    """Muestra el menú principal con los colores del tema."""
    tema_actual = obtener_tema_activo(config)
    print(formato(config, "subtitulo",
                  f">> MENÚ PRINCIPAL  [Tema: {tema_actual.capitalize()}]"))
    print(formato(config, "texto", "   1. Ver demostración del tema"))
    print(formato(config, "texto", "   2. Cambiar tema (skin)"))
    print(formato(config, "texto", "   3. Cambiar color principal de texto"))
    print(formato(config, "texto", "   4. Recargar configuración desde " + NOMBRE_CONFIG))
    print(formato(config, "texto", "   5. Ver configuración actual"))
    print(formato(config, "texto", "   6. Salir"))
    print()


def main():
    habilitar_ansi_windows()

    # Buscar .theme.conf en el mismo directorio que el script
    directorio_script = os.path.dirname(os.path.abspath(__file__))
    ruta_config = os.path.join(directorio_script, NOMBRE_CONFIG)

    # Migrar desde theme.conf antiguo si existe y .theme.conf no
    ruta_antigua = os.path.join(directorio_script, "theme.conf")
    if os.path.exists(ruta_antigua) and not os.path.exists(ruta_config):
        os.rename(ruta_antigua, ruta_config)
        ocultar_fichero_windows(ruta_config)
        print(f"\n  Fichero migrado: theme.conf -> {NOMBRE_CONFIG}")

    print(f"\n  Configuración: {ruta_config}")
    config = cargar_configuracion(ruta_config)
    print()

    while True:
        mostrar_menu(config)
        opcion = input("  Elige una opción: ").strip()

        if opcion == "1":
            demostrar_tema(config)
        elif opcion == "2":
            cambiar_tema(config, ruta_config)
            config = cargar_configuracion(ruta_config)
        elif opcion == "3":
            cambiar_color_texto(config, ruta_config)
            config = cargar_configuracion(ruta_config)
        elif opcion == "4":
            config = cargar_configuracion(ruta_config)
            print(formato(config, "exito",
                          "\n  Configuración recargada correctamente."))
        elif opcion == "5":
            mostrar_configuracion_actual(config)
        elif opcion == "6":
            print(formato(config, "exito", "\n  ¡Hasta luego!\n"))
            break
        else:
            print(formato(config, "error", "\n  Opción no válida."))

        print()


if __name__ == "__main__":
    main()
