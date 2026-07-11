# Filtro de mediana
#
# El filtro de mediana sustituye cada píxel por la mediana de su area NxN. El filtrado de mediana
# es bueno para eliminar el ruido de una imagen preservando los bordes mientras se elimina el
# ruido de la imagen.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # Size es el tamaño del kernel. 1 (kernel3x3)、2 (kernel 5x5) o superior

    # El percentil controla el percentil de los valores utilizados dentro del núcleo. Por defecto,
    # cada píxel se sustituye por el quinto percentil adyacente (centro). Cuando se utiliza el
    # filtrado mínimo, se puede establecer este valor en 0; cuando se utiliza el filtrado del
    # cuartil inferior, se establece en 0,75; y cuando se utiliza el filtrado máximo, se establece
    # en 1. Cuando se utiliza el filtro del cuartil inferior, 0,75 cuando se utiliza el filtro del
    # cuartil superior y 1 cuando se utiliza el filtro máximo.

    img.median(1, percentile=0.5)

    print(clock.fps())
