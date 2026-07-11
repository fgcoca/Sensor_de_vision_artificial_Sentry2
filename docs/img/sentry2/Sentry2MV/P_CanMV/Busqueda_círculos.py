# Búsqueda de círculos
#
# Este ejemplo muestra cómo buscar círculos en la imagen utilizando la transformada de Hough
# https://en.wikipedia.org/wiki/Circle_Hough_Transform
#
# Ten en cuenta que el método find_circles() solo encontrará círculos que estén completamente
# dentro de la imagen. Los círculos que se salen de la imagen se ignoran...
import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565) # La escala de grises es más rápida.
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

while(True):
    clock.tick()
    img = sensor.snapshot().lens_corr(1.8)

    # Los objetos circulares tienen cuatro valores: x, y, r (radio) y magnitud. La
    # magnitud es la magnitud de la detección del círculo. Cuanto mayor sea,
    # mejor...

    # `threshold` controla cuántos círculos se encuentran. Aumenta su valor
    # para disminuir el número de círculos detectados...

    # `x_margin`, `y_margin` y `r_margin` controlan la fusión de círculos similares
    # en las direcciones x, y y r (radio).

    # r_min, r_max y r_step controlan qué radios de círculos se prueban.
    # Reducir el número de radios de círculos probados produce un gran aumento del rendimiento.

    for c in img.find_circles(threshold = 2000, x_margin = 10, y_margin = 10, r_margin = 10,
            r_min = 2, r_max = 100, r_step = 2):
        img.draw_circle(c.x(), c.y(), c.r(), color = (255, 0, 0))

        print(c)

    print("FPS %f" % clock.fps())
