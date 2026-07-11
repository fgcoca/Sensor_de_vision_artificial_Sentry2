# Filtro de umbral adaptativo

# Ejemplo que muestra el filtrado utilizando umbrales adaptativos.
# El método `mode(threshold=True)` adapta el umbral comparando la
# mediana de los píxeles proximos con el valor del píxel y restando luego un desplazamiento.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # El parámetro es el tamaño del kernel, que puede ser 0, 1 o 2
    # para kernels de 1x1, 3x3 o 5x5, respectivamente.

    img.mode(1, threshold=True, offset=5, invert=True)

    print(clock.fps())
