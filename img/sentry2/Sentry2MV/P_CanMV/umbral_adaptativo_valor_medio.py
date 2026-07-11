# Ejemplo de filtrado de umbral adaptativo medio
#
# Este ejemplo muestra el filtrado medio con procesamiento de umbral adaptativo. Cuando
# mean(threshold = True), el método mean() aplica un umbral adaptativo a la imagen comparando
# el valor medio de los píxeles circundantes menos un desplazamiento.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # El primer parámetro es el tamaño del kernel. N corresponde a un tamaño de núcleo de ((N * 2) + 1)^2.
    # Por ejemplo: 1 corresponde a un núcleo de 3x3, 2 corresponde a un núcleo de 5x5, y así sucesivamente.
    # Nota: No se debe utilizar valores superiores a 2.

    img.mean(2, threshold=True, offset=5, invert=True)

    print(clock.fps())
