# Inversión vertical - Espejo horizontal - Transposición
#
# Muestra cómo voltear verticalmente, reflejar horizontalmente o transponer una imagen.
#
# vflip=False, hmirror=False, transpose=False -> 0 grados de rotacion
# vflip=True,  hmirror=False, transpose=True  -> 90 grados de rotacion
# vflip=True,  hmirror=True,  transpose=False -> 180 grados de rotacion
# vflip=False, hmirror=True,  transpose=True  -> grados de rotacion

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

mills = time.ticks_ms()
counter = 0

while(True):
    clock.tick()

    img = sensor.snapshot().replace(vflip=(counter//2)%2,
                                    hmirror=(counter//4)%2,
                                    transpose=(counter//8)%2)

    if (time.ticks_ms() > (mills + 1000)):
        mills = time.ticks_ms()
        counter += 1

    print(clock.fps())
