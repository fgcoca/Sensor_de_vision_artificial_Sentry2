# Control de giro vertical
#
# Este ejemplo muestra cómo controlar si se puede voltear verticalmente la imagen.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (o GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Espera a que los ajustes surtan efecto
clock = time.clock()                # Crea un objeto clock (reloj) para realizar un seguimiento
                                    # de los FPS

# Cambia a False para deshacer el giro
sensor.set_vflip(True)

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen
    print(clock.fps())
