# Control de exposicion
#
# Este ejemplo muestra cómo controlar manualmente la exposición del sensor de la cámara en
# lugar de dejar que se ejecute el control de exposición automático.

# ¿Cuál es la diferencia entre el control de ganancia y el control de exposición?
#
# Bueno, al aumentar el tiempo de exposición de la imagen, se obtiene más  luz en la cámara.
# Esto proporciona la mejor relación señal-ruido. En general, siempre es conveniente aumentar
# el tiempo de exposición... excepto que, al aumentar el tiempo de exposición, se reduce la
# velocidad máxima posible de fotogramas y, si algo se mueve en la imagen, comenzará a desenfocarse
# más con un tiempo de exposición más alto. El control de ganancia permite aumentar la salida por
# píxel utilizando multiplicadores analógicos y digitales... sin embargo, también amplifica el
# ruido. Por lo tanto, lo mejor es dejar que la exposición aumente tanto como sea posible y luego
# utilizar el control de ganancia para compensar cualquier diferencia restante.

import sensor, image, time

# Cambia este valor para ajustar la exposición. Prueba con 10,0/0,1/etc.
EXPOSURE_TIME_SCALE = 1.0

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (o GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)

# Imprime el tiempo de exposición inicial para compararlo
print("Exposicion inicial == %d" % sensor.get_exposure_us())

sensor.skip_frames(time = 2000)     # Espera a que los ajustes surtan efecto
clock = time.clock()                # Crea un objeto reloj (clock) para realizar un seguimiento
                                    # de los FPS

# Debes desactivar el control automático de ganancia y el balance de blancos automático, ya que de
# lo contrario modificarán la ganancia de la imagen y anularán cualquier ajuste de exposición que
# haya establecido...

sensor.set_auto_gain(False)
sensor.set_auto_whitebal(False)

# Es necesario dejar que los ajustes anteriores se realicen...
sensor.skip_frames(time = 500)

current_exposure_time_in_microseconds = sensor.get_exposure_us()
print("Exposicion actual == %d" % current_exposure_time_in_microseconds)

# El control automático de exposición (AEC) está habilitado de forma predeterminada. Al llamar a
# la siguiente función se deshabilita el control automático de exposición del sensor. El argumento
# adicional 'exposure_us' anula el valor de exposición automática después de deshabilitar el AEC.

sensor.set_auto_exposure(False, \
    exposure_us = int(current_exposure_time_in_microseconds * EXPOSURE_TIME_SCALE))

print("Nueva exposicion == %d" % sensor.get_exposure_us())
# sensor.get_exposure_us() devuelve el tiempo de exposición exacto del sensor de la cámara en
# microsegundos. Sin embargo, este valor puede diferir del valor solicitado, ya que el código
# del sensor convierte el tiempo de exposición en microsegundos a un tiempo de row/pixel/clock
# que no coincide perfectamente con los microsegundos...

# Si deseas volver a activar la exposición automática, haz lo siguiente: sensor.set_auto_exposure(True)
# Ten en cuenta que el sensor de la cámara cambiará el tiempo de exposición.

# Al hacer lo siguiente: sensor.set_auto_exposure(False) Solo se desactiva la actualización del
# valor de exposición, pero no se cambia el valor de exposición que el sensor de la cámara
# determinó que era adecuado.

while(True):
    clock.tick()                    # actualiza clock y por tanto FPS
    img = sensor.snapshot()         # Toma una foto y devuelve la imagen
    print(clock.fps())
