Sentry2 tiene un chip WiFi ESP8285 integrado que se puede programar directamente con el IDE de Arduino para hacer reconocimiento online, transmisión de imágenes, AIoT y otras aplicaciones. El ESP8285 se puede utilizar como controlador para K210, que es una ayuda para la programación de IA sin dispositivo externo.

## <FONT COLOR=#007575>**Configurar el entorno de desarrollo**</font>
### <FONT COLOR=#AA0000>**Añade la placa ESP8266**</font>
En primer lugar, descarga e instala el IDE de Arduino: [Enlace a la web de descarga](https://www.arduino.cc/en/software/) o bien desde el [Github de Arduino](https://github.com/arduino/arduino-ide/releases).

Abre el IDE de Arduino:



![IDE de Arduino en modo Light](../img/sentry2/IDE_light.png)  



Si prefieres el modo "Dark o Nightly" puedes configurarlo desde "Archivo $\rightarrow$ Preferencias":



![IDE de Arduino en modo Dark](../img/sentry2/IDE_Dark.png)  



Para continuar con la configuración de la placa, abre el IDE de Arduino y haz clic en **Archivo $\rightarrow$ Preferencias**.

Escribe, o copia y pega, http://arduino.esp8266.com/stable/package_esp8266com_index.json en **URL Adicionales de gestor de placas**. Guarda los cambios.



![Configuración de URL adicional](../img/sentry2/URL_adicional.png)  
**URL a copiar:** *http://arduino.esp8266.com/stable/package_esp8266com_index.json*



Abre **Herramientas $\rightarrow$ Placa $\rightarrow$ Gestor de placas**



![Herramientas $\rightarrow$ Placa $\rightarrow$ Gestor de placas](../img/sentry2/herr_placas_gestor.png)  



En **Filtrar la búsqueda…** escribe **esp8266** y después clica en **Instalar**:



![Instalar gestor placa ESP8266](../img/sentry2/inst_placa_esp8266.png)  



Cuando finalice la instalación el IDE se mostrará así:



![Finalizada instalación placa ESP8266](../img/sentry2/fin_inst_placa_esp8266.png)  



#### <FONT COLOR=#0000FF>**Prueba simple**</font>
Abre **Herramientas $\rightarrow$ Placa $\rightarrow$ ESP8266… $\rightarrow$ Generic ESP8285 Module**.



![Abrir Herramientas $\rightarrow$ Placa $\rightarrow$ ESP8266… $\rightarrow$ Generic ESP8285 Module](../img/sentry2/abrir_esp8266.png)  



Abre **Archivo $\rightarrow$ Ejemplos $\rightarrow$ ESP8266 $\rightarrow$ Blink**.



![Abrir Archivo $\rightarrow$ Ejemplos $\rightarrow$ ESP8266 $\rightarrow$ Blink](../img/sentry2/abrir_esp8266_blink.png)  



Conecta Sentry2 a tu ordenador con un cable USB-C. Abre **Herramientas** y cambia la configuración como se muestra a continuación:

- Puerto：selecciona el puerto al que está conectado Sentry2. En la imagen ttyACM0
- Upload Speed：**“57600”**
- Crystal Frequency: **26 MHz”** o **40 MHz”**
- Builtin Led: **“4”**
- Reset Method：**“no dtr (aka ck)”**

!!! Info ""Sobre no dtr (aka ck)""
    El método de reinicio “no dtr (aka ck)” en el IDE de Arduino para placas ESP8266 se utiliza cuando el circuito de reinicio automático (normalmente controlado por el pin DTR) del convertidor de serie a USB no funciona correctamente. Esto puede deberse a diversas causas, como problemas con el controlador USB o la ausencia de la función de reinicio automático en la placa. Al seleccionarlo, el IDE no intentará utilizar el pin DTR para el reinicio y será necesario reiniciar la placa manualmente.



![Configuraciones en Herramientas](../img/sentry2/config_herr.png)  



Mueve el joystick hacia abajo y mantenlo en esa posición (NO lo presiones verticalmente).

En el IDE de Arduino, pulsa en el botón **Cargar** para iniciar la compilación y la carga del programa a la placa. Manten el joystick hacia abajo hasta que en la pantalla del IDE se muestre Writing at … (xx% progress).



![Acción sobre el joystick y botón Cargar](../img/sentry2/acciones_joys_carga.png)  
![Acción sobre el joystick y botón Cargar](../img/sentry2/acciones_joys_carga1.png)  



Se iniciará la carga.



![Inicio de la carga](../img/sentry2/ini_carga.png)  



!!! Note "Nota:"
    Si Sentry2 no entra automáticamente en modo de descarga, pruebe los siguientes métodos:
    * **Método 1**: con el dispositivo **apagado**, pulsa y manten pulsado el botón del joystick, conéctalo mediante el cable USB para encenderlo y suelta el botón.
    * **Método 2**: con Sentry2 **encendido**, pulsa y manten pulsado el botón del joystick y, a continuación, pulsa el botón RESET.

Espera que se cargue el 100%.



![Fin de la carga](../img/sentry2/fin_carga.png)  



Reinicia Sentry2 y ejecuta el algoritmo **“Custom”**. El indicador LED azul de WiFi del lado izquierdo se mantendrá encendido.



![Resultados prueba simple. LED azul](../img/sentry2/Prueba_simple_azul.png)  



El parpadeo del LED situado a la derecha deben coincidir con la configuración del programa: encendido durante dos segundos, apagado durante un segundo de manera continuada. Esto indica que el firmware se ha grabado correctamente.



![Resultados prueba simple. LED verde](../img/sentry2/Prueba_simple_verde.png)  



En el gif animado siguiente se ve el funcionamiento.



![Resultados prueba simple](../img/sentry2/Prueba_simple_anim.gif)  



### <FONT COLOR=#AA0000>**Solución de problemas**</font>
Si el comportamiento observado no coincide con la descripción anterior, considera las siguientes posibles causas:

- **Código de ejemplo incorrecto**. Comprueba que el programa de ejemplo flasheado coincida con el contenido esperado. Compruebe el código fuente.
- **Fallo en la compilación del firmware**. Asegúrate de que la placa ESP8285 se haya añadido correctamente al IDE de Arduino.
- **Problemas con la carga del firmware**. Verifica el correcto funcionamiento de los botones de navegación durante la carga.Comprueba la configuración de carga:
    - Velocidad de carga.
    - Modo de reinicio.
    - Selección del puerto COM.
- **Errores de configuración del hardware**. Confirma las asignaciones de los puertos LED en el menú de configuración del hardware.
- **Algoritmo no habilitado**. Asegúrate de que el algoritmo personalizado está activado.
- **Otros problemas**: Pónte en contacto con el servicio técnico en ***support@aitosee.com*** para obtener más ayuda.

## <FONT COLOR=#007575>**Aplicaciones de demostración**</font>
Se proporcionan algunos programas WiFi de código abierto.

!!! Note "NOTAS:"
    NOTA 1: el AI Cloud Servide (servicio en la nube de IA) de terceros puede requerir una cuenta o un pago para utilizarla. Por favor, lea atentamente las condiciones de uso.

    NOTA 2: estas demostraciones sólo se utilizan como referencia para el uso de la función WiFi y no garantizan el rendimiento, seguridad o disponibilidad de la identificación.

### <FONT COLOR=#AA0000>Bemfa AIoT - Carga de imágenes</font>
Código Arduino → [sentry2_esp8285_bemfa_image_transfer.zip](https://tosee.readthedocs.io/en/latest/_downloads/950c9ed9c029c2c5c717fda0fcca5305/sentry2_esp8285_bemfa_image_transfer.zip)



![Bemfa AIoT - Carga de imágenes](../img/sentry2/Benfa.png)  



### <FONT COLOR=#AA0000>Bemfa AIoT - MQTT para Sentry2</font>
Código Arduino → [sentry2_esp8285_bemfa_mqtt_run_vision.zip](https://tosee.readthedocs.io/en/latest/_downloads/8453ff9578a1ff72a79c970a396aa8c8/sentry2_esp8285_bemfa_mqtt_run_vision.zip)



![Bemfa AIoT - MQTT para Sentry 2](../img/sentry2/Benfa1.png)  



### <FONT COLOR=#AA0000>Baidu AI - Clasificación de ingredientes por URL</font>
Código Arduino → [sentry2_esp8285_baidu_ingredient_classify_by_url.zip](https://tosee.readthedocs.io/en/latest/_downloads/b2b6e3aa796caef9d94946093cbd9f2f/sentry2_esp8285_baidu_ingredient_classify_by_url.zip)



![Baidu AI - Clasificación de ingredientes por URL](../img/sentry2/Baidu.png)  



### <FONT COLOR=#AA0000>Baidu AI - Clasificación de ingredientes por imagen</font>
Código Arduino → [sentry2_esp8285_baidu_ingredient_classify_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/213ea58607489c99f888c3691a23c04a/sentry2_esp8285_baidu_ingredient_classify_by_image.zip)



![Baidu AI - Clasificación de ingredientes por URL](../img/sentry2/Baidu1.png)  



### <FONT COLOR=#AA0000>Baidu AI - Matricula</font>
Código Arduino → [sentry2_esp8285_baidu_ocr_license_plate_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/7adc88c456494825a4b66ba3885327a6/sentry2_esp8285_baidu_ocr_license_plate_by_image.zip)



![Baidu AI - Matricula](../img/sentry2/Baidu2.png)  



### <FONT COLOR=#AA0000>Baidu AI - OCR (Reconocimiento óptico de caracteres)</font>
Código Arduino → [sentry2_esp8285_baidu_ocr_general_basic_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/348fcb5f1ccb14655b08531eee5cbbb1/sentry2_esp8285_baidu_ocr_general_basic_by_image.zip)


![Baidu AI - OCR (Reconocimiento óptico de caracteres)](../img/sentry2/Baidu3.png)  



### <FONT COLOR=#AA0000>Baidu AI - Clasificación general de objetos</font>
Código Arduino → [sentry2_esp8285_baidu_general_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/7284a7af7e4b9a7db1b228e1bbae628a/sentry2_esp8285_baidu_general_by_image.zip)


![Baidu AI - Clasificación general de objetos](../img/sentry2/Baidu4.png)  



### <FONT COLOR=#AA0000>Baidu AI - Gestos</font>
Código Arduino → [sentry2_esp8285_baidu_gesture_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/42edfbf6498b0b23ad78f1376f2839c0/sentry2_esp8285_baidu_gesture_by_image.zip)


![Baidu AI - Gestos](../img/sentry2/Baidu5.png)  



### <FONT COLOR=#AA0000>Microsoft Azure - Clasificación general de objetos</font>
Necesitas una cuenta de Azure para utilizar esta demostración. Tienes más detalles en la página de inicio de Azure: [https://azure.microsoft.com/es-es/](https://azure.microsoft.com/es-es/)

Código Arduino → [sentry2_esp8285_microsoft_azure_detect_objects_by_image.zip](https://tosee.readthedocs.io/en/latest/_downloads/49df44f30dc9f62cf0fbfd76042c8c3f/sentry2_esp8285_microsoft_azure_detect_objects_by_image.zip)



![Microsoft Azure - Clasificación general de objetos](../img/sentry2/Azure.png)  



### <FONT COLOR=#AA0000>Transmisión de imágenes y mando a distancia</font>
Código Arduino → [sentry2_esp8285_image_transfer_remoter.zip](https://tosee.readthedocs.io/en/latest/_downloads/aabff8254bf5d03ddc6e7baba90e057d/sentry2_esp8285_image_transfer_remoter.zip)


![Transmisión de imágenes y mando a distancia](../img/sentry2/trans_images.png)  



### <FONT COLOR=#AA0000>Activa visión desde el chip WiFi</font>
Código Arduino → [sentry2_esp8285_run_vision.zip](https://tosee.readthedocs.io/en/latest/_downloads/4b40d0a83f5c0f08d71b5908d30f00b7/sentry2_esp8285_run_vision.zip)



![Activa visión desde el chip WiFi](../img/sentry2/act_vision_desde__chip_wifi.png)  


