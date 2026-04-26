import numpy as np
#Dataset
documentos = [
    # DOC 0
    "La indexación en bases de datos mejora el rendimiento de las consultas.",
    # DOC 1
    "La indexación facilita búsquedas rápidas en sistemas de información complejos.",
    # DOC 2 - FAVORECE TF-IDF: palabra repetida muchísimas veces en texto largo
    "La indexación es clave. La indexación mejora rendimiento. La indexación permite acceso eficiente. "
    "La indexación se usa en sistemas. La indexación organiza datos. La indexación optimiza procesos. "
    "La indexación es importante. La indexación reduce costos. La indexación acelera consultas. "
    "La indexación estructura información. La indexación es una técnica esencial en bases de datos modernas.",
    # DOC 3
    "En PostgreSQL la indexación mejora las consultas y evita recorridos completos de tablas.",
    # DOC 4
    "La optimización mediante indexación permite acceder a los datos de forma eficiente.",
    # DOC 5 - FAVORECE BM25: tiene ambas palabras de la búsqueda en contexto real
    "La indexación avanzada es una técnica especializada que optimiza consultas complejas en bases de datos.",
    # DOC 6
    "El desarrollo frontend con React permite crear interfaces dinámicas y reutilizables.",
    # DOC 7
    "Los patrones de diseño ayudan a estructurar software escalable y mantenible.",
    # DOC 8 - FAVORECE BM25: tiene ambas palabras en contexto claro
    "Las técnicas de indexación avanzada incluyen árboles B+ y estructuras de hash para optimizar el acceso.",
    # DOC 9 - Contexto general
    "La arquitectura moderna usa indexación, caché y distribución para mejorar el rendimiento.",
    # DOC 10 - FAVORECE TF-IDF: spam de la palabra, TF altísimo pero sin contexto
    "indexación indexación indexación indexación indexación indexación indexación indexación indexación indexación "
    "indexación indexación indexación indexación indexación indexación indexación indexación indexación indexación"
]

def calculo_idf(termino_buscado, documentos):
    N = len(documentos)
    df = sum(1 for doc in documentos if termino_buscado in doc.split())
    idf = np.log(N / df) if df > 0 else 0
    return idf

def calculo_tf(termino_buscado, documento):
    return documento.split().count(termino_buscado) / len(documento.split())

def calculo_tf_idf(termino_buscado, documento, idf):
    tf = calculo_tf(termino_buscado, documento)
    return tf * idf

def promedio_documentos(documentos):
    total_palabras = sum(len(doc.split()) for doc in documentos)
    return total_palabras / len(documentos) if documentos else 0

def calcular_BM25(termino_buscado, documento, idf, k1=1.5, b=0.75, avg_doc_length=1):
    tf = calculo_tf(termino_buscado, documento)
    doc_length = len(documento.split())
    bm25_score = idf * ((tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (doc_length / avg_doc_length))))
    return bm25_score

# BUSCAR Y MOSTRAR RESULTADOS
def buscar(query, ordenar_por):

    terminos = query.lower().split()
    avg_len = promedio_documentos(documentos)

    resultados = []
    for i in range(len(documentos)):
        doc = documentos[i].lower()
        score_tfidf = 0.0
        score_bm25  = 0.0

        for termino in terminos:
            idf = calculo_idf(termino, [d.lower() for d in documentos])
            score_tfidf += calculo_tf_idf(termino, doc, idf)
            score_bm25  += calcular_BM25(termino, doc, idf, avg_doc_length=avg_len)

        resumen = documentos[i][:50] + "..."
        resultados.append([i, score_tfidf, score_bm25, resumen])

    if ordenar_por == "TF-IDF":
        resultados.sort(key=lambda x: x[1], reverse=True)
    else:
        resultados.sort(key=lambda x: x[2], reverse=True)

    print(f"\nResultados para: '{query}' (ordenado por {ordenar_por})\n")
    print(f"{'Doc':<6} {'TF-IDF':>10} {'BM25':>10}   Contenido")
    print("-" * 80)
    for r in resultados:
        print(f"Doc {r[0]:<3} {r[1]:>10.6f} {r[2]:>10.6f}   {r[3]}")

    # Explicación según la opción
    if ordenar_por == "TF-IDF":
        print("\n>>> POR QUÉ TF-IDF GANA AQUÍ:")
        print("    El Doc 5 tiene la palabra 'indexación' repetida 24 veces en un texto de solo 24 palabras.")
        print("    TF-IDF le da el puntaje más alto porque su única función es contar qué tan frecuente es un término en el documento.")
        print("    BM25 en cambio le baja el puntaje porque nota que el documento es demasiado corto y la palabra está demasiado repetida para ser útil.")
    else:
        print("\n>>> POR QUÉ BM25 GANA AQUÍ:")
        print("    La palabra 'avanzada' aparece únicamente en los Docs 5 y 8, y en ambos casos está dentro de una oración con sentido.")
        print("    BM25 toma en cuenta la longitud del documento y qué tan bien encaja el término en él, por eso les da un puntaje más alto que TF-IDF.")
        print("    TF-IDF también los encuentra pero no tiene forma de saber si el término está bien usado o no, solo sabe que está ahí.")

# MENÚ
op = 0
while op != 4:
    op = int(input(
        "\nMenú de opciones:\n"
        "1. Buscar término\n"
        "2. Comparación donde TF-IDF supera a BM25\n"
        "3. Comparación donde BM25 supera a TF-IDF\n"
        "4. Salir\n"
        "Seleccione una opción: "
    ))

    if op == 1:
        query = input("Ingrese el término a buscar: ")
        buscar(query, "TF-IDF")

    elif op == 2:
        buscar("indexación", "TF-IDF")

    elif op == 3:
        buscar("avanzada", "BM25")

    elif op == 4:
        print("Saliendo del programa...")

    else:
        print("Opción no válida.")