# Este ejemplo muestra el uso del filtrado bilateral en una imagen en color.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas

    img = sensor.snapshot()         # Obtener una imagen

    # color_sigma: Controla lo cerca que deben estar los píxeles de color para que se difuminen juntos
    # Los valores más pequeños significan que deben estar más cerca de.
    # Los valores más altos son menos estrictos

    # space_sigma: Controla la distancia mínima que deben tener entre sí los píxeles espaciales
    # para que se difuminen juntos. Un valor más pequeño significa que deben estar más cerca.
    # Un valor más grande es menos estricto.

    # Ejecutar el núcleo en cada píxel de la imagen
    img.bilateral(3, color_sigma=0.1, space_sigma=1)

    # Tengase en cuenta que el filtro bilateral puede introducir defectos en la imagen si se
    # establece color_sigma/space_sigma de forma agresiva. Aumenta los valores sigma hasta que
    # desaparezcan los defectos si los hay.

    print(clock.fps())

