# Rutinas de filtrado bilateral
# Este ejemplo muestra el uso del filtrado bilateral en una imagen en escala de grises

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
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

    # Ejecutar el algoritmo para cada pixel de la imagen
    img.bilateral(3, color_sigma=0.1, space_sigma=1)

    # Ten en cuenta que los filtros bilaterales pueden introducir defectos en la imagen
    # Si observas un defecto, aumenta el valor sigma hasta que el defecto desaparezca。

    print(clock.fps())

