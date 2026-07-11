# Rotación
#
# Este ejemplo muestra cómo utilizar rotation_corr()

import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time = 2000)
clock = time.clock()

w = sensor.width()
h = sensor.height()

TARGET_POINTS = [(0,   0),   # (x, y) ¡CÁMBIAME!
                 (w-1, 0),   # (x, y) ¡CÁMBIAME!
                 (w-1, h-1), # (x, y) ¡CÁMBIAME!
                 (0,   h-1)] # (x, y) ¡CÁMBIAME!

# Ángulo de rotación por fotograma...
X_ROTATION_DEGREE_RATE = 5
Y_ROTATION_DEGREE_RATE = 0.5
Z_ROTATION_DEGREE_RATE = 0
X_OFFSET = 0
Y_OFFSET = 0

ZOOM_AMOUNT = 1 # Valores más bajos reducen y valores más altos aumentan
FOV_WINDOW = 25 # Entre 0 y 180. Representa el campo de visión de la ventana de la escena
                # al girar la imagen en el espacio tridimensional.
                # Cuando se acerca a 0, las líneas parecen más rectas a medida que la ventana
                # se aleja de la imagen que gira en el espacio tridimensional.
                # En el espacio tridimensional, los valores más altos acercan la ventana a la
                # imagen, lo que provoca una mayor distorsión de la perspectiva, lo que en
                # ocasiones puede hacer que la imagen tridimensional se cruce con la ventana de la escena.

x_rotation_counter = 0
y_rotation_counter = 0
z_rotation_counter = 0

while(True):
    clock.tick()

    img = sensor.snapshot().rotation_corr(x_rotation = x_rotation_counter, \
                                          y_rotation = y_rotation_counter, \
                                          z_rotation = z_rotation_counter, \
                                          x_translation = X_OFFSET, \
                                          y_translation = Y_OFFSET, \
                                          zoom = ZOOM_AMOUNT, \
                                          fov = FOV_WINDOW, \
                                          corners = TARGET_POINTS)

    x_rotation_counter += X_ROTATION_DEGREE_RATE
    y_rotation_counter += Y_ROTATION_DEGREE_RATE
    z_rotation_counter += Z_ROTATION_DEGREE_RATE

    print(clock.fps())
