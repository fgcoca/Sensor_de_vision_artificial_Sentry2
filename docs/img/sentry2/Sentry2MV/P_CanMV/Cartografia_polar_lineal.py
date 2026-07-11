# Ejemplo de mapeo de coordenadas polares lineales
# Este ejemplo muestra cómo reproyectar una imagen utilizando una transformación de coordenadas
# polares lineales. Las imágenes polares lineales resultan útiles, ya que las rotaciones se traducen
# en desplazamientos lineales a lo largo del eje X, mientras que los cambios lineales en la escala
# se convierten en desplazamientos lineales a lo largo del eje Y.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (también puede ser GRAYSCALE)）
sensor.set_framesize(sensor.QQVGA)  # Tamaño de salida de la cámara QQVGA (160x120)
sensor.skip_frames(time = 2000)     # Saltar fotogramas cada 2000ms
clock = time.clock()                # Crea un objeto reloj para calcular la frecuencia de imagen

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot().linpolar(reverse=False)

    print(clock.fps())
