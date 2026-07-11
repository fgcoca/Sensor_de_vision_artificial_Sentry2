# Ejemplo de información del histograma de la imagen
#
# Este script calcula el histograma de la imagen y lo imprime.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE) # o RGB565.
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
sensor.set_auto_gain(False) # Debe estar desactivado para el seguimiento del color
sensor.set_auto_whitebal(False) # Debe estar desactivado para el seguimiento del color
clock = time.clock()

while(True):
    clock.tick()
    img = sensor.snapshot()
    # Obtiene el histograma en escala de grises de la imagen en 8 intervalos.
    # El valor predeterminado de los intervalos es 256 y puede estar entre 2 y 256.
    print(img.get_histogram(bins=8))
    print(clock.fps())

