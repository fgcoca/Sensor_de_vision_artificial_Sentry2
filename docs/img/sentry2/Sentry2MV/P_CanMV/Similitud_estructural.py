# Similitud estructural (SSIM)
#
# Este ejemplo muestra cómo utilizar el algoritmo SSIM para detectar diferencias entre dos imágenes.
# El algoritmo SSIM compara bloques de píxeles de 8x8 entre dos imágenes para determinar un
# grado de similitud entre ambas.

import sensor, image, os, time

# Es probable que la imagen haya cambiado si sim.min() es inferior a este valor
MIN_TRIGGER_THRESHOLD = -0.4

sensor.reset() # Inicializa el sensor
sensor.set_pixformat(sensor.RGB565) # o sensor.GRAYSCALE
sensor.set_framesize(sensor.QVGA) # o sensor.QQVGA (u otros)
sensor.skip_frames(time = 2000) # Hace que los nuevos ajustes surtan efecto
sensor.set_auto_whitebal(False) # Desactiva el balance de blancos
clock = time.clock() # Rastrea los FPS

# Toma del bufer de la RAM un fotograma para asignar un segundo búfer de fotogramas.
# Hay mucha más RAM en el búfer de fotogramas que en la pila de MicroPython.
# Sin embargo, después de hacer esto, tendrás mucha menos RAM para algunos algoritmos...
# Por lo tanto, ten en cuenta que ahora es mucho más fácil evitar problemas de RAM.
# Sin embargo, la diferenciación de fotogramas no utiliza mucho del espacio adicional en
# el búfer de fotogramas.
# Pero cosas como AprilTags sí lo hacen y no funcionarán si haces esto...
# extra_fb = sensor.alloc_extra_fb(sensor.width(), sensor.height(), sensor.RGB565)

extra_fb = image.Image(size=(sensor.width(), sensor.height()))

print("A sólo unos segundos de guardar la imagen de fondo...")
sensor.skip_frames(time = 2000) # Dale tiempo al usuario para prepararse
# extra_fb.replace(sensor.snapshot())
extra_fb.draw_image(sensor.snapshot(), 0, 0)
print("¡Imagen de fondo guardada!")

while(True):
    clock.tick() # Sigue los milisegundos transcurridos entre instantáneas (snapshots)
    img = sensor.snapshot() # Toma una foto y devuelve la imagen
    sim = img.get_similarity(extra_fb)
    change = "- Cambio -" if sim.min() < MIN_TRIGGER_THRESHOLD else "- Sin cambio -"

    print(clock.fps(), change, sim)
