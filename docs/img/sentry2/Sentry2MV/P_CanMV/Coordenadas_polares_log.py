# Coordenadas polares logarítmicas
# Este ejemplo muestra cómo reproyectar una imagen utilizando la transformación de coordenadas polares
# logarítmicas. Las imágenes de coordenadas polares logarítmicas resultan útiles, ya que las rotaciones
# se convierten en traslaciones a lo largo del eje X y los cambios de escala exponenciales (x², x⁴, etc.)
# se transforman en traslaciones lineales a lo largo del eje Y.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot().logpolar(reverse=False)

    print(clock.fps())
