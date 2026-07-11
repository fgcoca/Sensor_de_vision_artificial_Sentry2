# Rutina de filtro valor medio

# Ejemplo de filtrado del valor medio. El filtro de media es el filtro de media estándar para areas NxN
# El filtrado del valor medio elimina el ruido de una imagen difuminando todo el contenido

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen

    # El único argumento es el tamaño del kernel. N corresponde a un tamaño de kernel ((N*2)+1)^2.
    # Por ejemplo, 1 == kernel 3x3, 2 == kernel 5x5, etc.
    # Nota: Nunca debería ser necesario utilizar un valor superior a 2.

    img.mean(1)

    print(clock.fps())
