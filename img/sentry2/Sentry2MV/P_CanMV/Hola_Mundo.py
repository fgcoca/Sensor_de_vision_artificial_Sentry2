# Hola Mundo
#
# Haz clic en el botón verde de la esquina inferior izquierda del IDE para empezar a ejecutar el script

import sensor, image, time, lcd

lcd.init()                          # Inicialización de la pantalla
lcd.clear(lcd.GREEN)                # Borra la pantalla y ponla de color verde

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen
    lcd.display(img)                # Mostrar la imagen en pantalla
    print(clock.fps())              # La previsualización de la imagen en el IDE reduce la velocidad de fotogramas
