## <FONT COLOR=#007575>**Pantalla de visualización**</font>

~~~py
# Ejemplo de LCD
#
# Nota: Para ejecutar este ejemplo, necesitarás un sensor IA con pantalla LCD.
#
# Esta pantalla LCD te permite ver el búfer de fotogramas sobre la marcha.

import sensor, image, lcd

sensor.reset() # Inicializa el sensor IA
sensor.set_pixformat(sensor.RGB565) # o sensor.GRAYSCALE
sensor.set_framesize(sensor.QVGA) # Tamaño de fotograma QVGA (320 x 240) especial para LCD Shield
lcd.init() # Inicializa la pantalla LCD

while(True):
    lcd.display(sensor.snapshot()) # Toma una foto y muestra la imagen

# Podras ver la misma imagen en la pantalla y en la camara de CanMV.
~~~

<font size="6">
[Descargar el programa lcd.py](../img/sentry2/Sentry2MV/P_CanMV/lcd.py)
</font>
