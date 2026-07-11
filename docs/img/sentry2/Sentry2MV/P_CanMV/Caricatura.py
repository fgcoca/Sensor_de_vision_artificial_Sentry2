# Rutina de filtro de caricaturización
# Este ejemplo muestra un filtro de caricaturización sencillo en una imagen.
# El filtro de caricaturización funciona conectando regiones de píxeles similares en una imagen
# y sustituyendo los píxeles de estas regiones por el valor medio de la región.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565) # o GRAYSCALE...
sensor.set_framesize(sensor.QVGA) # o QQVGA...
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()

    # seed_threshold: Controla el crecimiento máximo del área de coloración. Al ampliarla,
    # se fusionarán más píxeles.

    # floating_threshold: La diferencia máxima entre píxeles al controlar el área de crecimiento.
    # Si se establece un valor alto, se combinarán rápidamente todos los píxeles de la imagen.
    # Se recomienda reducirlo.

    # cartoon() Regiones que satisfacen ambas restricciones de crecimiento...

    img = sensor.snapshot().cartoon(seed_threshold=0.05, floating_thresholds=0.05)

    print(clock.fps())
