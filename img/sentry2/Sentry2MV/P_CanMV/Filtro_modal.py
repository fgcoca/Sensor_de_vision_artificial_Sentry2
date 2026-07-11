# Rutina de filtro modal
#
# Este ejemplo muestra el filtrado modal. El filtrado modal es una operación altamente no lineal que
# sustituye cada píxel por el modo de su area proxima NxN.
# Evitese utilizar filtros modales en imágenes RGB565. Provocan errores en los bordes de la imagen.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # Size es el tamaño del kernel, 1 (kernel de 3x3)、2 (kernel de 5x5)

    img.mode(1)

    print(clock.fps())
