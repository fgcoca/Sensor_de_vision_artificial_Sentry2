# Control manual del balance de blancos
#
# Este ejemplo muestra cómo controlar manualmente la ganancia del balance de blancos del sensor
# en lugar de dejar que se ejecute el control AWB.

# El balance de blancos se consigue ajustando los valores de ganancia R/G/B de manera que el color
# medio de la imagen sea gris. El algoritmo de balance de blancos automático (AWB) lo hace por ti,
# pero normalmente obtiene un resultado diferente cada vez que enciende la cámara, lo que dificulta
# conseguir los ajustes de seguimiento del color correctos. Al registrar manualmente los valores de
# ganancia que desees y luego forzarlos al sensor al iniciar la cámara, puedes controlar los colores
# que ve la cámara.

import sensor, image, time

sensor.reset()                      # Reiniciar e inicializar Sentry2
sensor.set_pixformat(sensor.RGB565) # Formato de salida de la cámara RGB565 (o GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # Tamaño de salida de la cámara QVGA (320x240)
sensor.skip_frames(time = 2000)     # Espera a que los ajustes surtan efecto
clock = time.clock()                # Crea un objeto clock (reloj) para realizar un seguimiento
                                    # de los FPS

# Aquí puedes controlar las ganancias del balance de blancos. El primer valor es la ganancia
# R en db, seguido de la ganancia G en db y, a continuación, la ganancia B en db.
#
# Descomenta la siguiente línea con los valores de ganancia que desees

sensor.set_auto_whitebal(False, rgb_gain_db = (0.0, 0.0, 0.0))

# Nota: Si se introduce (0.0, 0.0, 0.0) para la ganancia, el resultado será cercano a cero. No
# esperes que el valor exacto introducido sea igual al valor resultante.

while(True):
    clock.tick()                    # Actualizar el reloj que calcula la velocidad en fotogramas
    img = sensor.snapshot()         # Obtener una imagen
    print(clock.fps(), \
        sensor.get_rgb_gain_db())   # Imprime las ganancias RGB actuales de AWB
