# Ejemplo de filtrado de umbral adaptativo mediana.

# Este ejemplo muestra el filtrado mediana con umbral adaptativo. Cuando median(threshold=True),
# el método median() aplica un umbral adaptativo a la imagen comparando la mediana de los píxeles
# circundantes menos un desplazamiento.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # El primer parámetro es el tamaño del kernel. N corresponde a un tamaño de kernel de ((N * 2) + 1)^2.
    # Por ejemplo: 1 corresponde a un kernel de 3x3, 2 corresponde a un kernel de 5x5, y así sucesivamente.

    # El segundo parámetro "percentil" denota el percentil seleccionado del area proxima NxN.
    # 0,5 representa la mediana, 0,25 el cuartil inferior y 0,75 el cuartil superior.

    img.median(1, percentile=0.5, threshold=True, offset=5, invert=True)

    print(clock.fps())
