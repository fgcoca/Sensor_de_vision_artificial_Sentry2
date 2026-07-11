# Reconocimiento de un solo color
#
# Este ejemplo muestra el seguimiento de códigos de un solo color el sensor IA
#
# Un código de color es una mancha compuesta por dos o más colores. El ejemplo siguiente solo
# rastreará objetos de color que contengan  los dos colores siguientes.

import sensor, image, time, math

# Umbrales de seguimiento del color (L mín., L máx., A mín., A máx., B mín., B máx.)
# Los siguientes umbrales realizan un seguimiento general de los elementos rojos/verdes.
# Es posible que desees ajustarlos...
thresholds = [(30, 100, 15, 127, 15, 127), # generic_red_thresholds -> el índice es 0, por lo que el código es == (1 << 0)
              (30, 100, -64, -8, -32, 32)] # generic_green_thresholds -> el índice es 1, por lo que el código es == (1 << 1)
#  Los códigos se combinan con la operación OR cuando 'merge=True' para 'find_blobs'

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
        if blob.code() == 3: # r/g codigo == (1 << 1) | (1 << 0)
            # Estos valores dependen de que la mancha no sea circular; de lo contrario, serán inestables.
            # if blob.elongation() > 0.5:
            #     img.draw_edges(blob.min_corners(), color=(255,0,0))
            #     img.draw_line(blob.major_axis_line(), color=(0,255,0))
            #     img.draw_line(blob.minor_axis_line(), color=(0,0,255))
            # Estos valores son estables en todo momento
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            # Nota: la rotación del blob es única solo para 0-180.
            img.draw_keypoints([(blob.cx(), blob.cy(), int(math.degrees(blob.rotation())))], size=20)
    print(clock.fps())
