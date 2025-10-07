from PIL import Image
import os


def recortar_imagenes(directorio_entrada, directorio_salida, coordenadas):
    """
    Recorta todas las imágenes en el directorio de entrada según las coordenadas dadas
    y guarda las imágenes recortadas en el directorio de salida.
    """
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    for archivo in os.listdir(directorio_entrada):
        if archivo.endswith(('.png', '.jpg', '.jpeg')):
            ruta_entrada = os.path.join(directorio_entrada, archivo)
            ruta_salida = os.path.join(directorio_salida, archivo)

            with Image.open(ruta_entrada) as img:
                ancho, alto = img.size  # Obtener dimensiones reales
                print(f"Procesando {archivo} - Tamaño: {img.size}")

                # Ajustar la coordenada derecha al ancho real de la imagen
                izquierda, arriba, derecha, abajo = 0, 716, ancho, min(
                    2615, alto)

                # Verificar que el recorte no sea inválido
                if arriba >= abajo:
                    print(
                        f"Error: Recorte inválido en {archivo} - Altura resultante cero")
                    continue

                img_recortada = img.crop((izquierda, arriba, derecha, abajo))
                img_recortada.save(ruta_salida)
                print(f"Imagen recortada guardada en: {ruta_salida}")


# Configuración
directorio_entrada = r"D:\Escritorio\recorte de paginas python\capturas_libro"
directorio_salida = r"D:\Escritorio\recorte de paginas python\paginas_recortadas"

recortar_imagenes(directorio_entrada, directorio_salida, (0, 716, 3088, 2615))
