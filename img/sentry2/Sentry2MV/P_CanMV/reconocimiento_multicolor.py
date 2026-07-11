# Reconocimiento de combinaciones multicolores
#
# Este ejemplo muestra el seguimiento de códigos multicolores utilizando el sensor IA
#
# Un código de color es una mancha compuesta por dos o más colores. El ejemplo siguiente solo
# rastreará objetos de color que contengan dos o más de los colores que se indican a continuación.

import sensor, image, time

# Umbrales de seguimiento del color (L mín., L máx., A mín., A máx., B mín., B máx.)
# Los siguientes umbrales realizan un seguimiento general de los elementos rojos/verdes.
# Es posible que desees ajustarlos...
thresholds = [(30, 100, 15, 127, 15, 127), # generic_red_thresholds -> el índice es 0, por lo que el código es == (1 << 0)
              (30, 100, -64, -8, -32, 32), # generic_green_thresholds -> el índice es 1, por lo que el código es == (1 << 1)
              (0, 15, 0, 40, -80, -20)] # generic_blue_thresholds -> el índice es 2, por lo que el código es == (1 << 2)
# Los códigos se combinan con la operación OR cuando 'merge=True' para 'find_blobs'

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
sensor.set_auto_gain(False) # Debe estar desactivado para el seguimiento del color
sensor.set_auto_whitebal(False) # Debe estar desactivado para el seguimiento del color
clock = time.clock()

# Solo las manchas que tienen más píxeles que 'pixel_threshold' y más área que 'area_threshold'
# son devueltas por 'find_blobs'.
# Cambia 'pixels_threshold' y 'area_threshold' si cambias la resolución de la cámara.
# Se debe establecer 'merge=True' para fusionar las manchas de color superpuestas para los
# códigos de color.

while(True):
    clock.tick()
    img = sensor.snapshot()
    for blob in img.find_blobs(thresholds, pixels_threshold=100, area_threshold=100, merge=True):
        if blob.code() == 3: # r/g code
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            img.draw_string(blob.x() + 2, blob.y() + 2, "r/g")
        if blob.code() == 5: # r/b code
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            img.draw_string(blob.x() + 2, blob.y() + 2, "r/b")
        if blob.code() == 6: # g/b code
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            img.draw_string(blob.x() + 2, blob.y() + 2, "g/b")
        if blob.code() == 7: # r/g/b code
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            img.draw_string(blob.x() + 2, blob.y() + 2, "r/g/b")
    print(clock.fps())
