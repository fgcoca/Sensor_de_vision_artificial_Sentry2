# Ecualización del histograma
#
# Este ejemplo muestra cómo se puede utilizar la ecualización de histograma para mejorar
# el contraste de una imagen

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()

    img = sensor.snapshot().histeq()

    print(clock.fps())
