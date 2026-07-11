# Detección de bordes con Canny:
#
# Este ejemplo muestra el detector de bordes Canny
# https://es.wikipedia.org/wiki/Algoritmo_de_Canny

import sensor, image, time

sensor.reset() # Inicializar el sensor
sensor.set_pixformat(sensor.GRAYSCALE) # o sensor.RGB565
sensor.set_framesize(sensor.QQVGA) # o sensor.QVGA (u otros)
sensor.skip_frames(time = 2000) # Confirma los nuevos ajustes

clock = time.clock() # Controla los FPS
while(True):
    clock.tick() # Seguimiento de los milisegundos transcurridos entre instantáneas
    img = sensor.snapshot() # Toma una foto y devuelve la imagen
    # Uso del detector de bordes Canny
    # img.find_edges(image.EDGE_CANNY, threshold=(50, 80))
    # Detección de bordes más rápida y sencilla
    img.find_edges(image.EDGE_SIMPLE, threshold=(100, 255))
    print(clock.fps()) # CanMV Cam funciona aproximadamente a la mitad de velocidad mientras tanto
