# Rutina de filtrado en escala de grises
# Este ejemplo muestra cómo eliminar las partes brillantes de una imagen.
# Puedes hacerlo utilizando el método binary() con el parámetro "zero =".

# Al eliminar las partes brillantes de la imagen, puedes utilizar histeq() en la imagen sin
# que los valores atípicos de las partes sobresaturadas de la imagen corrompan el algoritmo...

import sensor, image, time

sensor.reset()                         # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.GRAYSCALE) # Formato de salida de la cámara GRAYSCALE (también puede ser RGB565）
sensor.set_framesize(sensor.QQVGA)     # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)        # Saltar fotogramas cada 2000ms
clock = time.clock()                   # Crea un objeto reloj para calcular la frecuencia de imagen

thresholds = (220, 255)

while(True):
    clock.tick() # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot().binary([thresholds], invert=False, zero=True)

    print(clock.fps())
