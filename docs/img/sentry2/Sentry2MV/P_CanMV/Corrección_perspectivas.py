# Corrección de perspectivas
#
# Ejemplo que muestra cómo utilizar rotation_corr() para corregir la distorsión de la perspectiva y,
# a continuación, rotar la nueva imagen corregida hacia la derecha en el espacio 3D para tener en
# cuenta el movimiento.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

# La imagen se distorsionará de forma que los siguientes puntos se conviertan en nuevos.
#
#   (0,   0)
#   (w-1, 0)
#   (w-1, h-1)
#   (0,   h-1)
#
# Intenta colocar los siguientes puntos en las esquinas de un
# cuadrilátero (en el sentido de las agujas del reloj).
# Puedes obtener puntos en la imagen haciendo clic y arrastrando
# el búfer de fotogramas y registrando los valores que se muestran en el widget del histograma.

w = sensor.width()
h = sensor.height()

TARGET_POINTS = [(0,   0),   # (x, y) ¡CÁMBIAME!
                 (w-1, 0),   # (x, y) ¡CÁMBIAME!
                 (w-1, h-1), # (x, y) ¡CÁMBIAME!
                 (0,   h-1)] # (x, y) ¡CÁMBIAME!

while(True):
    clock.tick()

    img = sensor.snapshot().rotation_corr(corners = TARGET_POINTS)

    print(clock.fps())
