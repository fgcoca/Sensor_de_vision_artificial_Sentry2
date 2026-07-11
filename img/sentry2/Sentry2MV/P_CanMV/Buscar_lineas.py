# Buscar líneas
#
# Este ejemplo muestra cómo buscar líneas en la imagen. Por cada objeto de línea
# encontrado en la imagen, se devuelve un objeto de línea que incluye la rotación de la línea.

# Nota: La detección de líneas se realiza mediante la transformada de Hough:
# http://en.wikipedia.org/wiki/Hough_transform

# find_lines() encuentra líneas de longitud infinita. Utiliza find_line_segments() para
# encontrar líneas no infinitas.

enable_lens_corr = False # Activar para líneas más rectas...

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565) # La escala de grises es más rápida
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

# Todas las línea tienen un método `theta()` para obtener su ángulo de rotación en grados.
# Puedes filtrar las líneas según su ángulo de rotación.

min_degree = 0
max_degree = 179

# Todas las líneas también tienen métodos `x1()`, `y1()`, `x2()` y `y2()` para obtener sus
# puntos finales, y un método `line()` para obtener todos los valores anteriores como una
# tupla de 4 valores para `draw_line()`

while(True):
    clock.tick()
    img = sensor.snapshot()
    if enable_lens_corr: img.lens_corr(1.8) # para lentes de 2,8 mm...

    # El `umbral` controla cuántas líneas se encuentran en la imagen. Solo se detectan las
    # líneas con sumas de magnitud de diferencia de bordes superiores al `umbral`...

    # Más información sobre el `umbral`: cada píxel de la imagen aporta un valor de magnitud
    # a una línea. La suma de todas las contribuciones es la magnitud de esa línea. Luego,
    # cuando se fusionan las líneas, sus magnitudes se suman. Tenga en cuenta que `threshold`
    # filtra las líneas con magnitudes bajas antes de fusionarlas. Para ver la magnitud de
    # las líneas no fusionadas, establezca `theta_margin` y `rho_margin` en 0...

    # `theta_margin` y `rho_margin` controlan la fusión de líneas similares. Si las diferencias
    # entre los valores theta y rho de dos líneas son menores que los márgenes, entonces se fusionan.

    for l in img.find_lines(threshold = 1000, theta_margin = 25, rho_margin = 25):
        if (min_degree <= l.theta()) and (l.theta() <= max_degree):
            img.draw_line(l.line(), color = (255, 0, 0))
            # print(l)

    print("FPS %f" % clock.fps())

# Acerca de los valores rho negativos:
#
# Una tupla [theta+0:-rho] es igual que [theta+180:+rho].
