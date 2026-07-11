# Control automático de ganancia
#
# Este ejemplo muestra cómo controlar la ganancia del sensor utilizando el algoritmo de control
# automático de ganancia.

# ¿Cuál es la diferencia entre el control de ganancia y el control de exposición?
#
# Bueno, al aumentar el tiempo de exposición de la imagen, se obtiene más luz en la cámara. Esto
# proporciona la mejor relación señal-ruido. En general, siempre es conveniente aumentar el tiempo
# de exposición... excepto que, al aumentar el tiempo de exposición, se reduce la velocidad máxima
# posible de fotogramas y, si algo se mueve en la imagen, comenzará a desenfocarse más con un
# tiempo de exposición mayor. El control de ganancia permite aumentar la salida por píxel
# utilizando multiplicadores analógicos y digitales... sin embargo, también amplifica el ruido.
# Por lo tanto, lo mejor es dejar que la exposición aumente tanto como sea posible y luego utilizar
# el control de ganancia para compensar cualquier diferencia restante.

# Podemos lograr lo anterior estableciendo un límite máximo de ganancia en el algoritmo de control
# automático de ganancia. Una vez establecido, el algoritmo tendrá que aumentar el tiempo de
# exposición para satisfacer cualquier necesidad de ganancia, en lugar de utilizar la ganancia para
# hacerlo. Sin embargo, esto tiene el inconveniente de que el tiempo de exposición varía más cuando
# cambia la iluminación, en comparación con una exposición constante y un cambio en la ganancia.


import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (o GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)

# El límite máximo de ganancia en db es de aproximadamente 24 db para el sensor OV7725
sensor.set_auto_gain(True, gain_db_ceiling = 16.0) # Ganancia predeterminada

# ¡Atención! Si estableces el límite máximo de ganancia en un valor demasiado bajo sin ajustar
# el valor objetivo del control de exposición, obtendrá una gran oscilación del control de
# exposición si está activado.

sensor.skip_frames(time = 2000)     # Espera a que los ajustes surtan efecto
clock = time.clock()                # Crea un objeto clock (reloj) para realizar un seguimiento
                                    # de los FPS

while(True):
    clock.tick()                    # actualiza clock y por tanto FPS
    img = sensor.snapshot()         # Toma una foto y devuelve la imagen
    print("FPS %f, Ganancia %f dB, Esposicion %d us" % \
        (clock.fps(), sensor.get_gain_db(), sensor.get_exposure_us()))
