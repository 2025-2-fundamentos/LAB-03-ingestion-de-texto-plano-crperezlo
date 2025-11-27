"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel

import pandas as pd
import re

def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """

    with open("files/input/clusters_report.txt", "r") as archivo:
        lineas = archivo.readlines()

    data = []
    
    # Variables para ir acumulando los valores de cada cluster
    cluster = None
    cantidad_palabras = 0
    porcentaje_palabras = 0
    palabras_clave = ""

    #las primeras 4 lineas son encabezados
    for linea in lineas[4:]:
        partes = linea.strip().split()

        if partes:
            #en caso de que la linea comience con un numero, es una nuevi cluster.
            if partes[0].isdigit():
                # Si ya teníamos un cluster en proceso, lo guardamos antes de iniciar uno nuevo
                if cluster is not None:
                    texto = " ".join(palabras_clave.split()).rstrip(".")
                    data.append({
                        "cluster": cluster,
                        "cantidad_de_palabras_clave": cantidad_palabras,
                        "porcentaje_de_palabras_clave": porcentaje_palabras,
                        "principales_palabras_clave": texto
                    })

                #Nuevo cluster
                cluster = int(partes[0])
                cantidad_palabras = int(partes[1])
                porcentaje_palabras = float(partes[2].replace(",", "."))
                palabras_clave = " ".join(partes[4:])

            else:
                #mass palabras para el mismo cluster se agregan al string existente
                palabras_clave += " " + " ".join(partes).rstrip(".")

        #linea en blanco cierra el cluster actual
        else:
            if cluster is not None:
                texto = " ".join(palabras_clave.split()).rstrip(".")
                data.append({
                    "cluster": cluster,
                    "cantidad_de_palabras_clave": cantidad_palabras,
                    "porcentaje_de_palabras_clave": porcentaje_palabras,
                    "principales_palabras_clave": texto
                })
           
                cluster = None
                palabras_clave = ""

    #Por si el archivo no termina con una linea en blanco
    if cluster is not None:
        texto = " ".join(palabras_clave.split()).rstrip(".")
        data.append({
            "cluster": cluster,
            "cantidad_de_palabras_clave": cantidad_palabras,
            "porcentaje_de_palabras_clave": porcentaje_palabras,
            "principales_palabras_clave": texto
        })

    df = pd.DataFrame(
        data,
        columns=[
            "cluster",
            "cantidad_de_palabras_clave",
            "porcentaje_de_palabras_clave",
            "principales_palabras_clave",
        ],
    )

    return df

print(pregunta_01())