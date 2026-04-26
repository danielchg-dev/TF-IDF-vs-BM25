# TF-IDF-vs-BM25
Este proyecto compara el comportamiento de los algoritmos de recuperación de información **TF-IDF** y **BM25** sobre un conjunto de documentos, evidenciando en qué casos cada uno genera un score superior al otro.

## 🛠️ Requisitos Previos
Antes de comenzar, asegúrate de tener:
* Instalado **Python 3.10 o superior**

## 🚀 Configuración del Entorno
Sigue estos pasos para ejecutar el código en tu máquina local:

### 1. Clonar el repositorio

### 2. Abrir una terminal (en VS Code: ctrl + ñ)

### 3. Crear y activar un entorno virtual

En Windows:
```bash
python -m venv venv
```
```bash
.\venv\Scripts\activate
```

En macOS/Linux:
```bash
python3 -m venv venv
```
```bash
source venv/bin/activate
```

### 4. Instalar dependencias (numpy)
```bash
pip install numpy
```

## 💻 Uso
Para ejecutar el script principal:
```bash
python .\app.py
```

## 🗒️ Opciones del menú
* **Opción 1 – Buscar término:** Ingresa cualquier palabra y obtén los scores TF-IDF y BM25 para cada documento.
* **Opción 2 – TF-IDF supera a BM25:** Busca `indexación` y muestra cómo TF-IDF le da score máximo a un documento con repetición excesiva de la palabra (spam), mientras BM25 lo penaliza.
* **Opción 3 – BM25 supera a TF-IDF:** Busca `avanzada` y muestra cómo BM25 premia documentos con el término en contexto real, dando scores más altos que TF-IDF.
* **Opción 4 – Salir**

## ✅ Ejemplos de ejecución y analisis de resultados
### Busqueda de un termino elegido
![alt text](<Ejemplo_busqueda.png>)
### TF-IDF con Score superior
![alt text](<Ejemplo de TF-IDF superior.png>)
#### Opción 2 – Por qué TF-IDF gana
El Doc 5 tiene la palabra *indexación* repetida 24 veces en un texto de solo 24 palabras. TF-IDF le da el puntaje más alto porque su única función es contar qué tan frecuente es un término dentro del documento. BM25 en cambio le baja el puntaje porque nota que el documento es demasiado corto y la palabra está demasiado repetida para ser útil.
### BM25 con Score superior
![alt text](<Ejemplo de BM25 superior.png>)
#### Opción 3 – Por qué BM25 gana
La palabra *avanzada* aparece únicamente en los Docs 5 y 8, y en ambos casos está dentro de una oración con sentido. BM25 toma en cuenta la longitud del documento y qué tan bien encaja el término en él, por eso les da un puntaje más alto que TF-IDF. TF-IDF también los encuentra pero no tiene forma de saber si el término está bien usado o no, solo sabe que está ahí.
