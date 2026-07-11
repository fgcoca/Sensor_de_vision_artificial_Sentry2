# Control manual de ganancia
#
# Este ejemplo muestra cómo controlar manualmente la ganancia del sensor en lugar de dejar que
# se ejecute el control automático de ganancia.
#
#¿Cuál es la diferencia entre el control de ganancia y el control de exposición?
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

# Cambia este valor para ajustar la ganancia. Prueba con 10,0/0/0,1/etc.
GAIN_SCALE = 1.0

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (o GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)

# Imprime la ganancia inicial para compararla
print("Ganancia inicial == %f db" % sensor.get_gain_db())

sensor.skip_frames(time = 2000)     # Espera a que los ajustes surtan efecto
clock = time.clock()                # Crea un objeto clock (reloj) para realizar un seguimiento
                                    # de los FPS

# Debea desactivar el control automático de exposición y el balance de blancos automático, ya
# que de lo contrario modificarán la exposición de la imagen y anularán cualquier ajuste de
# ganancia que haya establecido...

sensor.set_auto_exposure(False)
sensor.set_auto_whitebal(False)

# Es necesario dejar que los ajustes anteriores se realicen...

sensor.skip_frames(time = 500)

current_gain_in_decibels = sensor.get_gain_db()
print("Ganancia actual == %f db" % current_gain_in_decibels)

# El control automático de ganancia (AGC) está habilitado de forma predeterminada. Al llamar a
# la siguiente función se deshabilita el control automático de ganancia del sensor. El argumento
# adicional 'gain_db' anula el valor de ganancia automática después de deshabilitar el AGC

sensor.set_auto_gain(False, \
    gain_db = current_gain_in_decibels * GAIN_SCALE)

print("Nueva ganancia == %f db" % sensor.get_gain_db())
# sensor.get_gain_db() devuelve los decibelios exactos de ganancia del sensor
# Sin embargo, este número puede ser diferente al que se ordenó porque el código del sensor
# convierte la ganancia en un valor de ganancia pequeño y grande que no puede aceptar todos
# los valores posibles...

# Si deseas volver a activar la ganancia automática, haz lo siguiente: sensor.set_auto_gain(True)
# Ten en cuenta que el sensor cambiará la ganancia como desees.

# Al hacer lo siguiente: sensor.set_auto_gain(False)
# Solo se desactiva la actualización del valor de ganancia, pero no se cambia el valor de ganancia
# que el sensor determinó que era adecuado.

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen
    print(clock.fps())
