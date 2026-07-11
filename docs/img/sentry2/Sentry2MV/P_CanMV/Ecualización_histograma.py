# Ejemplo de ecualización del histograma
#
# Utilizar la ecualización de histograma para mejorar el contraste de una imagen

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()

    # Un clip_limit inferior a 0 proporciona una ecualización adaptativa normal del histograma,
    # lo que puede dar lugar a una gran cantidad de ruido de contraste...

    # Un clip_limit de 1 no hace nada. Para obtener los mejores resultados, utiliza un valor
    # ligeramente superior a 1, como se muestra a continuación. Cuanto más alto sea el valor,
    # más se acercará a la ecualización adaptativa estándar del histograma con grandes cambios
    # de contraste

    img = sensor.snapshot().histeq(adaptive=True, clip_limit=3)

    print(clock.fps())
