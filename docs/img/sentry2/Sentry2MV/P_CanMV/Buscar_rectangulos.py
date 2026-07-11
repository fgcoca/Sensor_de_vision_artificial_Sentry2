# Buscar rectángulos
#
# Este ejemplo muestra cómo encontrar rectángulos en la imagen utilizando el código de detección
# de umbral cuádruple del código de etiquetas de April. El algoritmo de detección de umbral
# cuádruple detecta rectángulos de una manera extremadamente robusta y es mucho mejor que los
# métodos basados en la transformada de Hough. Por ejemplo, puede detectar rectángulos incluso
# cuando la distorsión de la lente hace que esos rectángulos parezcan curvados.
# ¡Los rectángulos redondeados no son ningún problema! (Pero, dado el caso, el código también
# detectará círculos de radio pequeño)...

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565) # La escala de grises es más rápida (160 x 120 como máximo en CanMV-M7)
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()
    img = sensor.snapshot()

    # El `umbral` siguiente debe establecerse en un valor lo suficientemente alto como para
    # filtrar el ruido.
    # Rectángulos detectados en la imagen que tienen magnitudes de borde bajas. Los rectángulos
    # tienen magnitudes de borde mayores cuanto más grandes y contrastados son...

    for r in img.find_rects(threshold = 10000):
        img.draw_rectangle(r.rect(), color = (255, 0, 0))
        for p in r.corners(): img.draw_circle(p[0], p[1], 5, color = (0, 255, 0))
        print(r)

    print("FPS %f" % clock.fps())
