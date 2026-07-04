# Intercala PDF

Herramienta sencilla en Python para combinar dos archivos PDF: uno que contiene las páginas impares y otro que contiene las páginas pares. Genera un único PDF con todas las páginas en el orden correcto.

## Características

- Combina PDFs de páginas impares (1, 3, 5...) y pares (2, 4, 6...).
- Opción para invertir el orden de las páginas pares (útil si el escaneo se realizó al revés).
- Validación de archivos de entrada.

## Requisitos

- Python 3.x
- Librería `pypdf`

## Instalación

1. Clona este repositorio o descarga el archivo `intercala.py`.
2. Instala las dependencias necesarias:

```bash
pip install -r requirements.txt
```

## Uso

Para intercalar dos PDFs:

```bash
python intercala.py impares.pdf pares.pdf -o resultado.pdf
```

### Argumentos

- `impares`: Ruta al PDF con las páginas impares.
- `pares`: Ruta al PDF con las páginas pares.
- `-o`, `--output`: Nombre del PDF de salida (por defecto: `resultado.pdf`).
- `--invertir-pares`: Invierte el orden de las páginas del segundo PDF antes de intercalar.

## Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
