# Tomar una fotografía y guardarla en el sistema de archivos.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QQVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

print("¡Estás en cámara!")

img = sensor.snapshot()             # Haz una foto

# Guardar la imagen como jpg, png, bmp u otro formato

img.save("home/fede/canmvide/pruebas/ejemplo.jpeg")

print("Listo. La camara se reinicio para ver la imagen guardada.")
