# Regresión lineal robusta
#
# Este ejemplo muestra cómo utilizar el método get_regression() en su cámara CanMV para obtener
# la regresión lineal de una región de interés (ROI). Con este método, puedes
# construir fácilmente  un robot capaz de seguir líneas que apuntan en la misma dirección
# pero que en realidad no están conectadas. Utilza find_blobs() en líneas que estén conectadas
# para obtener mejores opciones de filtrado y control.
#
# En este script utilizamos el argumento robust=True para get_regression(), que calcula la
# regresión lineal utilizando un algoritmo mucho más robusto, pero potencialmente mucho más
# lento. El algoritmo robusto se ejecuta en tiempo O(N^2) en la imagen. Por lo tanto, DEBES
# LIMITAR EL NÚMERO DE PÍXELES sobre los que trabaja el algoritmo robusto o, de lo contrario,
# el algoritmo puede tardar segundos en dar un resultado... ¡ESTABLECE EL UMBRAL CON MUCHO CUIDADO!

THRESHOLD = (0, 100) # Umbral de escala de grises para objetos oscuros...
BINARY_VISIBLE = True # Primero hazlo binario para que puedas ver en qué se está ejecutando la
                      # regresión lineal... aunque puede que baje los FPS.

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQQVGA) # 80 x 60 (4800 píxeles) - O(N^2) máx. = 2304000.
sensor.skip_frames(time = 2000)     # ADVERTENCIA: Si utiliza QQVGA, en ocasiones el
clock = time.clock()                # procesamiento de un fotograma puede tardar unos segundos.

while(True):
    clock.tick()
    img = sensor.snapshot().binary([THRESHOLD]) if BINARY_VISIBLE else sensor.snapshot()

    # Devuelve un objeto de línea similar a los objetos de línea devueltos por find_lines() y
    # find_line_segments(). Dispone de x1(), y1(), x2(), y2(), length(), theta() (rotación en
    # grados), rho() y magnitude().
    #
    # magnitude() representa lo bien que ha funcionado la regresión lineal. Significa algo
    # diferente para la regresión lineal robusta. En general, cuanto mayor sea el valor, mejor...
    line = img.get_regression([(255,255) if BINARY_VISIBLE else THRESHOLD], robust = True)

    if (line): img.draw_line(line.line(), color = 127)
    print("FPS %f, mag = %s" % (clock.fps(), str(line.magnitude()) if (line) else "N/A"))

# Acerca de los valores rho negativos:
#
# Una tupla [theta+0:-rho] es igual que [theta+180:+rho].
