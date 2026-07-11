# Esta rutina muestra cómo poner una imagen miniatura sobre la imagen vista

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas

    img = sensor.snapshot()         # Obtener una imagen

    small_img = img.mean_pooled(3, 3) # Generar una nueva imagen a partir de la original

    x = (img.width()//2)-(small_img.width()//2)
    y = (img.height()//2)-(small_img.height()//2)

    # Dibujar otra imagen sobre una imagen
    img.draw_image(small_img, x, y, x_scale=1, y_scale=1)

    print(clock.fps()) # imprimir frecuencia de imagen

