# Rutina de deteccion y eliminación de brillos en imágenes
# Este ejemplo muestra cómo eliminar los brillos de una imagen.
# Para ello, se puede utilizar el método binary() con el parámetro "zero ="

# La eliminación de los brillos de una imagen permite utilizar histeq() en la imagen
# sin que los valores atípicos de las partes sobresaturadas de la imagen corrompan el algoritmo

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

thresholds = (90, 100, -128, 127, -128, 127)

while(True):
    clock.tick() # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot().binary([thresholds], invert=False, zero=True)

    print(clock.fps())

