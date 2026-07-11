# Corrección gamma
#
# Este ejemplo muestra cómo desactivar la corrección gamma para que la imagen sea más brillante
# El método de corrección gamma también corrige el contraste y el brillo

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()

    # Corrección de gamma, contraste y brillo aplicada a cada canal
    img = sensor.snapshot().gamma_corr(gamma = 0.5, contrast = 1.0, brightness = 0.0)

    print(clock.fps())
