# Convierte la imagen mediante un filtro kernel.
#
# Esto  permite realizar conversiones de propósito general en una imagen.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QQVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

print("¡Estás en cámara!")

img = sensor.snapshot()             # Haz una foto

# Grabado en relieve de la imagen
img.morph(1, [+2, +1, +0,\
              +1, +1, -1,\
              +0, -1, -2])

# Guardar la imagen como jpg, png, bmp u otro formato
img.save("home/fede/canmvide/pruebas/ejemplo.jpeg")

print("Listo. La camara se reinicio para ver la imagen guardada.")
