# Regresión lineal rápida
#
# Este ejemplo muestra cómo utilizar el método get_regression() en la cámara conectada a CanMV
# para obtener la regresión lineal de una región de interés (ROI). Con este método, puedes
# construir fácilmente  un robot capaz de seguir líneas que apuntan en la misma dirección
# pero que en realidad no están conectadas. Utilza find_blobs() en líneas que estén conectadas
# para obtener mejores opciones de filtrado y control.
#
# Se denomina regresión lineal rápida porque utilizamos el método de mínimos cuadrados para ajustar
# la línea. Sin embargo, este método NO ES ADECUADO PARA IMÁGENES que tengan muchos puntos atípicos
# (o realmente ninguno) que distorsionen el ajuste de la línea...

THRESHOLD = (0, 100) # Umbral de escala de grises para objetos oscuros...
BINARY_VISIBLE = True # Primero hazlo binario para que puedas ver en qué se está ejecutando la
                      # regresión lineal... aunque puede que baje los FPS.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()
    img = sensor.snapshot().binary([THRESHOLD]) if BINARY_VISIBLE else sensor.snapshot()

    # Devuelve un objeto de línea similar a los objetos de línea devueltos por find_lines() y
    # find_line_segments(). Dispone de x1(), y1(), x2(), y2(), length(), theta() (rotación en grados),
    # rho() y magnitude().
    #
    # magnitude() representa lo bien que ha funcionado la regresión lineal. Va de (0, INF],
    # donde 0 se devuelve para un círculo. Cuanto más lineal sea la escena, mayor será la magnitud.

    line = img.get_regression([(255,255) if BINARY_VISIBLE else THRESHOLD])

    if (line): img.draw_line(line.line(), color = 127)
    print("FPS %f, mag = %s" % (clock.fps(), str(line.magnitude()) if (line) else "N/A"))

# Acerca de los valores rho negativos:
#
# Una tupla [theta+0:-rho] es igual que [theta+180:+rho].
