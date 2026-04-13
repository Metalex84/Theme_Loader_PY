# Theme Loader — Sistema de temas para consola

Aplicación de consola en Python que permite personalizar la apariencia del texto
mediante **temas predefinidos (skins)** y guardar la configuración en un fichero
oculto `.theme.conf`.

## Requisitos

- Python 3.6 o superior
- No requiere dependencias externas

## Ejecución

```
python theme_loader.py
```

## Menú principal

| Opción | Acción |
|--------|--------|
| 1 | Ver demostración del tema activo |
| 2 | Cambiar tema (skin) |
| 3 | Cambiar color principal de texto |
| 4 | Recargar configuración desde `.theme.conf` |
| 5 | Ver configuración actual |
| 6 | Salir |

## Temas disponibles

| Tema | Texto | Título | Borde | Descripción |
|------|-------|--------|-------|-------------|
| **Oscuro** | blanco | cyan sobre negro | `=` | Tema por defecto, clásico terminal oscuro |
| **Claro** | negro | azul sobre blanco | `-` | Colores pensados para fondos claros |
| **Océano** | cyan | blanco sobre azul | `~` | Tonos azules y cyan |
| **Bosque** | verde | amarillo sobre negro | `#` | Tonos verdes y tierra |
| **Fuego** | amarillo | amarillo sobre rojo | `*` | Tonos cálidos, rojo y amarillo |
| **Minimalista** | blanco | blanco (sin fondo) | *(sin borde)* | Sin negrita ni decoración |

## Fichero de configuración `.theme.conf`

Se crea automáticamente en el mismo directorio que el script.
En Windows se marca como fichero oculto.

### Estructura

```ini
# Colores disponibles: negro, rojo, verde, amarillo, azul, magenta, cyan, blanco
# Temas disponibles: oscuro, claro, oceano, bosque, fuego, minimalista

[tema]
activo = oceano

[colores]
titulo = blanco
subtitulo = cyan
texto = cyan
exito = verde
error = rojo
aviso = amarillo
resaltado = blanco

[fondo]
titulo = azul
resaltado = azul

[opciones]
negrita = si
borde = si
caracter_borde = ~
```

### Secciones

- **`[tema]`** — Nombre del tema activo. Cambia a `personalizado` si se modifica
  un color individual sin usar un tema predefinido.
- **`[colores]`** — Color de texto para cada tipo de elemento (titulo, subtitulo,
  texto, exito, error, aviso, resaltado).
- **`[fondo]`** — Color de fondo (solo para los tipos que lo necesiten).
- **`[opciones]`** — Negrita (`si`/`no`), borde decorativo (`si`/`no`) y carácter
  del borde.

### Colores válidos

`negro`, `rojo`, `verde`, `amarillo`, `azul`, `magenta`, `cyan`, `blanco`

## Edición manual

Puedes editar `.theme.conf` con cualquier editor de texto. Para ver los cambios
en la aplicación, usa la opción **4 — Recargar configuración**.

En Windows, al ser un fichero oculto, puedes mostrarlo con:

```
attrib -H .theme.conf
```
