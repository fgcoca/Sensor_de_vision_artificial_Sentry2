# Distorsión

# Este ejemplo muestra cómo utilizar métodos de corrección de distorsión para rectificar problemas
# de distorsión de imágenes.
# Aumente el valor de strength (potencia) hasta que aparezcan líneas rectas en la vista.
# zoom representa el factor de escala aplicado a la imagen. El valor predeterminado es 1.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()

    img = sensor.snapshot().lens_corr(strength = 2.0, zoom = 1.0)

    print(clock.fps())
