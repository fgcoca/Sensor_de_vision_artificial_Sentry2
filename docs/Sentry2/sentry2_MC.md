## <FONT COLOR=#007575>**Principio de funcionamiento**</font>
### <FONT COLOR=#AA0000>**Preparación**</font>
Para utilizar Sentry2, primero debes emparejarlo con un controlador principal, como la serie Arduino, Micro:bit, las placas de desarrollo ESP32 STEAMakers y micro:STEAMakers, etc. Conecta Sentry2 al controlador principal mediante un cable de datos PH2.0.

!!! Info "Cable PH2.0"
    Un cable de datos PH2.0, también conocido como cable JST PH2.0, es un tipo de cable con un conector pequeño de 2 mm de paso, comúnmente utilizado en electrónica para conectar componentes como baterías, motores, sensor Sentry2 y placas de circuito. Tiene cuatro pines y se utiliza para transmitir datos y energía.

Prepara un ordenador conectado a la red, instalale el software de programación gráfica necesario y conecta el controlador principal al ordenador mediante un cable USB.

### <FONT COLOR=#AA0000>**Proceso de interacción de datos**</font>



![Proceso de interacción de datos](../img/sentry2/MC/proceso_datos.png)  



Sentry2 tiene decenas de registros. La lectura y escritura de estos registros permite activar o desactivar algoritmos, configurar parámetros y obtener resultados de reconocimiento. Al leer o escribir en ellos, el controlador principal debe seguir un proceso de operación específico. Con el fin de facilitar su uso, todos los procesos de operación se han encapsulado en bibliotecas de controladores que admiten múltiples programas de software y lenguajes de programación.

El controlador principal se comunica con Sentry2 mediante los modos I2C o UART. En el modo I2C, los registros se pueden leer y escribir directamente, mientras que en el modo UART las operaciones deben seguir el protocolo de comunicación propietario de Sentry2. Al programar con la biblioteca de controladores gráficos, no es necesario preocuparse por el proceso específico de interacción de datos y no es posible operar los registros directamente.

## <FONT COLOR=#007575>**Flujo de trabajo**</font>
El proceso básico de interacción entre Sentry2 y el controlador principal se muestra en el siguiente diagrama:



![Diagrama del flujo de trabajo](../img/sentry2/MC/flujo_trabajo.png)  



Un programa tipo, como el que se muestra a continuación, se divide en dos partes: "Inicialización" y "Adquisición de resultados y procesos".



![Bloques "al iniciar" y "para siempre" tipo](../img/sentry2/MC/bloques_start_forever.png)  



### <FONT COLOR=#AA0000>**Establecer el modo de comunicación**</font>
El modo de comunicación del controlador principal debe ser compatible con el de Sentry2.

Sentry2 admite los modos de comunicación I2C y UART.

Las velocidades de transmisión compatibles con el modo UART son las siguientes: 9600, 19200, 38400, 57600, 115200, 921600, 1152000, 2000000.

Las direcciones de dispositivo disponibles son de 0x60 a 0x63. La configuración predeterminada es el modo I2C y la dirección predeterminada es 0x60.



![Establecer el modo de comunicación](../img/sentry2/MC/Establecer_modo_comunicación.png)  
***Establecer el modo de comunicación por hardware o por software***



### <FONT COLOR=#AA0000>**Ejecutar/Detener algoritmos**</font>
Sentry2 permite usar varios algoritmos a la vez si se cumplen ciertos criterios. Pero esto hace que se tarde más en reconocer la imagen.

El algoritmo se puede ejecutar o detener cuando se necesite. Si no es necesario cambiar el algoritmo, se recomienda usarlo al iniciar el programa.

Si hay que cambiar de algoritmo, primero detenga el algoritmo actual y luego ejecute el nuevo algoritmo, con un retardo recomendado de unos 100 ms entre las dos operaciones.



![Ejecutar/Detener algoritmos](../img/sentry2/MC/Ejecutar_Detener_algoritmos.png)  



### <FONT COLOR=#AA0000>**Configurar el modo de funcionamiento del algoritmo**</font>
Algunos algoritmos admiten varios modos de trabajo.

|Algoritmo|Modo 1|Modo 2|Modo 3|Modo 4|Modo 5|
|---|---|---|---|---|---|
|Blob|Máximo 1 bloque de color simultaneamente (valor por defecto)|Máximo 2 bloques de color simultaneamente|Máximo 3 bloques de color simultaneamente|Máximo 4 bloques de color simultaneamente|Máximo 5 bloques de color simultaneamente|
|Apriltag|Formato 16H5|Formato 25H9|Formato 36H11 (valor por defecto)|--|--|
|Line|Máximo 1 segmento de línea simultaneamente (valor por defecto)|Máximo 2 segmentos de línea simultaneamente|Máximo 3 segmentos de línea simultaneamente|Máximo 4 segmentos de línea simultaneamente|Máximo 5 segmentos de línea simultaneamente|

Acciona el joystick para acceder a la página de configuración de cada algoritmo y realizar los ajustes:



![Configurar el modo de funcionamiento del algoritmo](../img/sentry2/MC/Configurar_modo_func_algoritmo.png)  



### <FONT COLOR=#AA0000>**Configurar los parámetros del algoritmo**</font>
Algunos algoritmos se pueden parametrizar según sea necesario. Los parámetros del algoritmo se configuran en «conjuntos» de 5 parámetros. Estos son los algoritmos y sus parámetros.

|Algoritmo|Parámetro 1|Parámetro 2|Parámetro 3|Parámetro 4|Parámetro 5|
|---|---|---|---|---|---|
|Color|Centro de la coordenada horizontal de la región reconocida|Centro de la coordenada vertical de la región reconocida|Ancho de la región reconocida|Alto de la región reconocida|Ninguno|
|Blob|Ninguno|Ninguno|Ancho mínimo del bloque de color objetivo|Alto mínimo del bloque de color objetivo|Color del bloque de color objetivo|
|Face|Ninguno|Ninguno|Ninguno|Ninguno|Aprender una cara o borrar los datos faciales|
|Learning|Ninguno|Ninguno|Ninguno|Ninguno|Aprender el objeto o borrar los datos de los objetos|

!!! Note "Nota:"
    Los algoritmos Color y Blob admiten múltiples conjuntos de parámetros. En el proceso de configuración de parámetros, se recomienda iniciar estableciendo el número de conjuntos de parámetros, cuyo valor predeterminado es 1 conjunto. Posteriormente, se debe especificar el ID de cada conjunto de parámetros.

    

    ![Configurar los parámetros del algoritmo](../img/sentry2/MC/Configurar_param_algoritmo.png)  

    

### <FONT COLOR=#AA0000>**Comprobar el recuento de resultados**</font>
Previamente a la obtención de los datos del resultado, es imperativo adquirir y comprobar el número de resultados devueltos por el algoritmo. En el caso de que el número sea mayor que 0, se puede inferir que el algoritmo ha detectado o reconocido el objeto en cuestión, y que los datos del resultado en el registro se han actualizado, convirtiéndose en válidos. En el caso de que el recuento sea 0, la adquisición de los datos del resultado del registro en ese momento carece de sentido.

Al recibir una instrucción de adquisición de resultados del controlador principal, Sentry2 captura un fotograma de imagen nuevo, lo procesa y, posteriormente, actualiza los datos de los resultados. Por lo tanto, existe un tiempo de espera, el cual depende principalmente de la velocidad de ejecución del algoritmo en uso.



![Comprobar el recuento de resultados](../img/sentry2/MC/Comprobar_recuento_resultados.png)  



### <FONT COLOR=#AA0000>**Adquirir datos de los resultados**</font>
El algoritmo en cuestión organiza los datos resultantes en grupos, donde cada grupo representa un único resultado. En el ámbito de la inteligencia artificial y el procesamiento de datos, ciertos algoritmos poseen la capacidad de detectar o reconocer múltiples objetos de manera simultánea. Como resultado de este proceso, se genera una serie de grupos de datos de resultados, cada uno de ellos identificado con un identificador único de resultado. En el momento de la adquisición de los datos, es preciso especificar el identificador de resultado.

Cada conjunto de datos de resultados contiene cinco valores de retorno, cuyo significado varía en función de los distintos algoritmos, como se muestra en la siguiente tabla:

|Algoritmo|Valor de retorno 1|Valor de retorno 2|Valor de retorno 3|Valor de retorno 4|Valor de retorno 5|
|---|---|---|---|---|---|
|Color|Valor del componente rojo R (rango 0-255)|Valor del componente verde G (rango 0-255)|Valor del componente azul B (rango 0-255)|Ninguno|Etiqueta de clasificación de color|
|Blob|Coordenada horizontal del centro del bloque de color|Coordenada vertical del centro del bloque de color|Ancho del bloque de color|Alto del bloque de color|Etiqueta de clasificación de color|
|Apriltag|Coordenada horizontal del centro de la tarjeta|Coordenada vertical del centro de la tarjeta|Ancho de la tarjeta|Alto de la tarjeta|Etiqueta de clasificación de la tarjeta|
|Line|Coordenada horizontal del extremo superior de la línea|Coordenada vertical del extremo superior de la línea|Coordenada horizontal del extremo inferior de la línea|Coordenada vertical del extremo inferior de la línea|Ángulo de inclinación del segmento de línea|
|Learning|Valor fijado|Valor fijado|Valor fijado|Valor fijado|Etiqueta de clasificación del objeto|
|Card|Coordenada horizontal del centro de la tarjeta|Coordenada vertical del centro de la tarjeta|Ancho de la tarjeta|Alto de la tarjeta|Etiqueta de clasificación de la tarjeta|
|Face|Coordenada horizontal del centro de la cara|Coordenada vertical del centro de la cara|Ancho de la cara|Alto de la cara|Etiqueta de clasificación de la cara|
|20Class|Coordenada horizontal del centro del objeto|Coordenada vertical del centro del objeto|Ancho del objeto|Alto del objeto|Etiqueta de clasificación del objeto|
|QrCode|Coordenada horizontal del centro del código QR|Coordenada vertical del centro del código QR|Ancho del código QR|Alto del código QR|Recuento de grupos de datos de resultados|
|Motion|Coordenada horizontal del centro del objeto|Coordenada vertical del centro del objeto|Valor fijado|Valor fijado|Ninguno|

!!! Note "Nota:"
    * En el proceso de adquisición de datos de resultados, se requiere la especificación del identificador del resultado siendo 1 el valor predeterminado asignado.

    

    ![Adquirir datos de los resultados](../img/sentry2/MC/Adquirir_datos_resultados.png)  

    

### <FONT COLOR=#AA0000>**Procesar datos de los resultados**</font>
Una vez que el controlador principal obtiene los datos de los resultados, tiene la capacidad de controlar otros periféricos, tales como un automóvil o un brazo robótico, con el propósito de completar las tareas asociadas.

|Valor de retorno|Significado|
|---|---|
|Coordenada horizontal (X) del centro|Indica la posición horizontal del objeto, en un rango de 0 a 100. X=50 indica que el objeto se encuentra en el centro horizontal, X<50 indica que el objeto se encuentra en la zona izquierda y X>50 indica que el objeto se encuentra en la zona derecha.|
|Coordenada vertical (Y) del centro|Indica la posición vertical del objeto, en un rango de 0 a 100. Y=50 indica que el objeto se encuentra en el centro vertical, Y<50 indica que el objeto se encuentra en la zona superior y Y>50 indica que el objeto se encuentra en la zona inferior.|
|Ancho (W) del objeto|A la misma distancia, cuanto más ancho es el objeto, mayor es el valor W. Cuando el mismo objeto se encuentra en diferentes posiciones, cuanto más cercana es la distancia, mayor es el valor W. Por lo tanto, el valor W se puede utilizar para calcular la distancia aproximada entre Sentry2 y el objeto.|
|Alto (H) del objeto|A la misma distancia, cuanto más alto es el objeto, mayor es el valor H. Cuando el mismo objeto se encuentra en diferentes posiciones, cuanto más cercana es la distancia, mayor es el valor H. Por lo tanto, el valor H se puede utilizar para calcular la distancia aproximada entre Sentry2 y el objeto.|
|Etiqueta de clasificación (L)|En virtud del valor L, el objeto en cuestión es susceptible de ser recuperado de la tabla de clasificación del algoritmo pertinente. En el caso del algoritmo Color, la etiqueta 3 representa el color rojo. Por su parte, en el algoritmo Card, la etiqueta 1 representa la palabra "Forward".|

Los valores de retorno de los algoritmos Color, Line y QrCode tienen significados diferentes. Por favor, procura procesar la información de acuerdo con las necesidades reales que se presenten.

## <FONT COLOR=#007575>**Programación en MakeCode**</font>
En el presente apartado se aborda la metodología para la utilización de la biblioteca de controladores gráficos en el entorno de programación MakeCode.

### <FONT COLOR=#AA0000>**Importar la biblioteca de controladores**</font>
[AITosee ha creado un repositorio en github](https://github.com/AITosee/pxt-sentry2) que se puede añadir como una extensión a MakeCode:

**Paso 1.** Abre e identificate en [Microsoft MakeCode para micro:bit](https://makecode.microbit.org/)  
**Paso 2.** Haz clic en el símbolo "**+ $\rightarrow$ Nuevo Proyecto**" para crear un nuevo proyecto  
**Paso 3.** Haz clic en "Extensiones" en la parte de abajo del menú de bloques o en la entrada "Extensiones" del menú que se despliega con el icono del engranaje. En el campo de búsqueda copia y pega el enlace siguiente:

```https://github.com/aitosee/pxt-sentry2```

![URL del repositorio a buscar](../img/sentry2/MC/URL_repo_Sentry2.png)  



**Paso 4.** Haz clic en la lupa o pulsa "Enter" y en la pantalla aparecerá el plugin de la extensión. Haz clic en el recuadro del plugin:



![Plugin listo para importar](../img/sentry2/MC/Plugin_Sentry2_import.png)  



!!! Info "Aviso:"
    Si has hecho clic sobre el botón "Importar archivo" se mostrará la siguiente pantalla, en la que se informa que **no se ha seleccionado ningín archivo**. Si haces clic en el botón verde "¡Adelante!" volverás a la pantalla principal sin que haya ocurrido nada.

    

    ![Si haces clic sobre el botón "Importar archivo"](../img/sentry2/MC/Plugin_Sentry2_import_mal.png)  

    

**Paso 5.** Si la importación es correcta en el IDE de MakeCode debe aparecer la opción "Sentry2 Vision Sensor".



![Extensión para Sentry2 añadida](../img/sentry2/MC/Plugin_Sentry2_importado.png)  



### <FONT COLOR=#AA0000>**Introducción a los bloque de programación**</font>
En la presente sección se aborda la descripción del empleo de cada uno de los bloques de código de la extensión añadida. El uso de bloques de código en otras bibliotecas de controladores gráficos es similar.

#### <FONT COLOR=#0000FF>**Configurar el modo de comunicación**</font>
Para interactuar con el controlador principal, configura el modo de comunicación correcto. En primer lugar, cambia Sentry2 al modo de comunicación requerido, asegúrate de que tanto este como el controlador principal estén correctamente conectados y, a continuación, llama al módulo de inicialización en el programa.

* **I2C:**



![Bloque](../img/sentry2/MC/B_3211.png)  



* **UART 9600(utilizando el puerto UART por defecto):**



![Bloque](../img/sentry2/MC/B_3212.png)  



* **UART 57600 (utilizando el puerto IO redirigido):**



![Bloque](../img/sentry2/MC/B_3213.png)  



#### <FONT COLOR=#0000FF>**Configurar el modo de balance de blancos**</font>
Sentry2 admite 4 modos en el menú desplegable: Auto, Lock, WhiteLight, y YellowLight (Auto, Bloqueo, Luz blanca y Luz amarilla). Consulta la sección Balance de blancos para obtener más información.

* **Auto**: este es el modo predeterminado, adecuado para situaciones generales y que puede satisfacer los requisitos de la mayoría de las aplicaciones.
* **Lock**: cuando se configura en este modo, Sentry2 debe apuntar hacia una superficie plana blanca para la calibración del color mientras se ejecuta el bloque de programación. Además, la calibración debe volver a realizarse después de reiniciar el dispositivo.
* **WhiteLight**: adecuado para entornos con iluminación blanca.
* **YellowLight**: adecuado para entornos con iluminación amarilla.



![Bloque](../img/sentry2/MC/B_322.png)  



#### <FONT COLOR=#0000FF>**Ejecución/parada del algoritmo**</font>
Ejecutar y detener algoritmos es muy práctico: basta con llamar al siguiente bloque y seleccionar el algoritmo. Aunque se pueden ejecutar varios algoritmos en paralelo en condiciones específicas, su ejecución paralela provocará una disminución de la tasa de reconocimiento. Si es necesario llamar a varios algoritmos de forma secuencial, se recomienda desactivar el algoritmo actual antes de activar el nuevo.



![Bloque](../img/sentry2/MC/B_323.png)  



#### <FONT COLOR=#0000FF>**Configurar los parámetros del algoritmo**</font>
Algunos algoritmos pueden parametrizarse según los requisitos de la aplicación, incluidos los algoritmos Color, Blob, Learning y Face.

==**(1) Color**==  
Este algoritmo puede configurar hasta 25 regiones de reconocimiento, y se pueden especificar las coordenadas centrales y el tamaño de cada región de reconocimiento.  
* **Configuración del recuento de conjuntos de parámetros**
        El rango del recuento de conjuntos de parámetros es de 1 a 25, y el valor predeterminado es 1.



![Bloque](../img/sentry2/MC/B_3251.png)  



* **Establecer coordenadas centrales**  
        Los rangos de valores de los parámetros x-coord (coordenada horizontal) e y-coord (coordenada vertical) van de 0 a 100. x-coord = 0 indica que se encuentra en el extremo izquierdo de la imagen y x-coord = 100 indica que se encuentra en el extremo derecho. y-coord = 0 indica que se encuentra en la parte superior de la imagen e y-coord = 100 indica que se encuentra en la parte inferior. (50, 50) indica el centro de la imagen.



![Bloque](../img/sentry2/MC/B_3252.png)  



* **Establecer el tamaño de la región de reconocimiento**  
        El ancho y el alto oscilan entre 0 y 100, siendo 0 el valor mínimo y 100 el máximo. Esto significa que el ancho y el alto de la región de detección están en proporción con la coordenada horizontal o vertical completa. Por ejemplo, un valor de ancho = 10 representa el ancho que ocupa el 10 % de la coordenada horizontal completa, y un valor de alto = 20 representa el alto que ocupa el 20 % de la coordenada vertical completa.  
        Cabe señalar que, dado que se utilizan coordenadas porcentuales y la relación entre la anchura y la altura de la pantalla es de 4:3, para representar una región de reconocimiento cuadrada, la relación entre la anchura y la altura de dicha región debe ser de 3:4. Por ejemplo, si la anchura es 12, la altura debe ser (12 × 4) / 3 = 16. Cuando la región de reconocimiento es relativamente grande, la velocidad de procesamiento del algoritmo disminuye.



![Bloque](../img/sentry2/MC/B_3253.png)  



A continuación se dan algunos ejemplos de configuración de estos parámetros:

    - Reconocimiento de región cuadrada en el centro exacto



![Bloque](../img/sentry2/MC/B_3254.png)  



    - Reconocimiento de región cuadrada en la esquina superior izquierda



![Bloque](../img/sentry2/MC/B_3255.png)  



    - Reconocimiento de región rectangular en la esquina inferior derecha



![Bloque](../img/sentry2/MC/B_3256.png)  



* **Establecer paramset ID**  
        El ID del conjunto de parámetros indica el número de serie de este conjunto de parámetros. El ID no debe exceder el número de conjuntos de parámetros especificado.

==**(2) Blob**==  
Este algoritmo puede detectar manchas, zonas o bloques de uno o varios colores. Al especificar los parámetros adecuados de anchura y altura mínimas, se pueden filtrar las pequeñas manchas de color que interfieren en el fondo.

* **Configuración del recuento de conjuntos de parámetros**  
        El rango del recuento de conjuntos de parámetros es de 1 a 6, y el valor predeterminado es 1.



![Bloque](../img/sentry2/MC/B_3257.png)  



* **Configuración del tamaño del blob**  
        El ancho mínimo y la altura mínima oscilan entre 0 y 100, donde 0 es el valor más pequeño y 100 el más grande. Aunque el color de un blob cumpla los requisitos, el algoritmo no lo determinará como un objetivo válido si su ancho o altura no superan el valor mínimo especificado.

* **Configuración del color objetivo**  
        Admite la detección simultánea de bloques de color de uno o varios colores entre los seis.

        - Detectar blobs de un solo color



![Bloque](../img/sentry2/MC/B_3258.png)  



    - Detectar blobs de multiples colores



![Bloque](../img/sentry2/MC/B_3259.png)  



==**(3) Aprendizaje/Caras**==  
Sentry2 puede aprender hasta 15 objetos o rostros. El aprendizaje y la eliminación de datos de objetos o rostros se pueden realizar mediante el botón de navegación, mientras que las operaciones para un ID específico solo se pueden realizar mediante comandos. El aprendizaje de un rostro solo se ejecutará después de que se haya detectado, mientras que la eliminación de datos de objetos/rostros se puede ejecutar en cualquier momento.

* **Numeración de parámetros:** el ID especificado.
* **Escribir 100 en param5:** aprender el objeto/rostro y asignar el ID especificado.
* **Escribir 0 en param5:** eliminar los datos del objeto/rostro correspondientes al ID especificado.



![Bloque](../img/sentry2/MC/B_32510.png)  
*Aprender un objeto y asignarle el ID 2*

![Bloque](../img/sentry2/MC/B_32511.png)  
*Borrar el rostro con ID 6*



#### <FONT COLOR=#0000FF>**Comprobación del recuento de resultados**</font>
Antes de obtener los datos del resultado, es imprescindible determinar si se han detectado o reconocido los objetos objetivo; de lo contrario, el controlador principal no podrá obtener datos válidos. Cada vez que Sentry2 responde a este comando, espera a que se procese una nueva imagen antes de devolver los resultados del reconocimiento. Por lo tanto, existe un cierto retraso.

Algunos algoritmos admiten el reconocimiento o la detección simultánea de varios objetos objetivo.



![Bloque](../img/sentry2/MC/B_326.png)  



#### <FONT COLOR=#0000FF>**Adquirir datos de resultados**</font>
La biblioteca de controladores proporciona múltiples bloques para obtener resultados de reconocimiento de diferentes algoritmos, incluidos un bloque genérico capaz de obtener coordenadas, tamaño y etiquetas de clasificación, así como bloques dedicados para algoritmos especiales. Los bloques relacionados con los resultados se clasifican en dos tipos: «obtención de valores de retorno» y «juicio condicional», lo que permite seleccionar de forma flexible los bloques necesarios según las necesidades específicas.

* Bloque genérico de obtención de resultados.



![Bloque](../img/sentry2/MC/B_3271.png)  



* Bloques de adquisición de valores de retorno



![Bloques](../img/sentry2/MC/B_3272.png)  



* Bloques para sentencias condicionales



![Bloques](../img/sentry2/MC/B_3273.png)  



## <FONT COLOR=#007575>**Ejemplos**</font>
### <FONT COLOR=#AA0000>**Programa típo**</font>



![Programa típo](../img/sentry2/MC/Programa_típo.png)  



!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S78938-12332-54308-00141" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Programa_tipo_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Color**</font>
Configuración comentada de los bloques "al iniciar" y "para siempre":



![Ej_Color_Sentry2: bloques "al iniciar" y "para siempre"](../img/sentry2/MC/Ej_Color_Sentry2_ini_loop.png)  



Función "boton_A" comentada:



![Ej_Color_Sentry2: función "boton_A"](../img/sentry2/MC/Ej_Color_Sentry2_botonA.png)  



Función "boton_B" comentada:



![Ej_Color_Sentry2: función "boton_B"](../img/sentry2/MC/Ej_Color_Sentry2_botonB.png)  



Función "Resultados" comentada:



![Ej_Color_Sentry2: función "Resultados"](../img/sentry2/MC/Ej_Color_Sentry2_Resultados.png)  



En la imagen siguiente vemos el programa completo con todas las funciones contraidas:



![Ej_Color_Sentry2](../img/sentry2/MC/Ej_Color_Sentry2.png)  



!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S00729-78769-10735-11245" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_Color_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Blob**</font>
!!! Info "Información importante:"
    Las comunicaciones serie las puedes establecer mediante programas como [Whippy Term](https://whippyterm.com/) o [PuTTY](https://www.chiark.greenend.org.uk/~sgtatham/putty/changes.html) o cualquier otro terminal serie de tu agrado.

Bloque "al iniciar" y funciones "UART" e "I2C":



![Ej_Blob_Sentry2](../img/sentry2/MC/Ej_Blob_Sentry2_ini.png)  



Bloque "para siempre":



![Ej_Blob_Sentry2](../img/sentry2/MC/Ej_Blob_Sentry2_loop.png)  



Función "Proceso tecla_A":



![Ej_Blob_Sentry2](../img/sentry2/MC/Ej_Blob_Sentry2_botonA.png)  



Función "Proceso tecla_B":



![Ej_Blob_Sentry2](../img/sentry2/MC/Ej_Blob_Sentry2_botonB.png)  



En la imagen siguiente vemos el programa completo con todas las funciones contraidas:



![Ej_Blob_Sentry2](../img/sentry2/MC/Ej_Blob_Sentry2.png)  



!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S87780-76963-61045-91452" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_Blob_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Apriltag$^*$**</font>
En la imagen siguiente vemos el programa completo con todas las funciones contraidas:



![Ej_Apriltag_Sentry2](../img/sentry2/MC/Ej_Apriltag_Sentry2.png)  



!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S74713-67340-85295-50083" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_apriltag_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Line**</font>

!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S43253-33880-52190-39663" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_line_sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Learning$^*$**</font>

!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S54435-05876-14378-56311" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_learning_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Card$^*$**</font>
En la imagen siguiente vemos el programa completo con unas funciones muy básicas definidas:



![Ej_Card_Sentry2](../img/sentry2/MC/Ej_Card_Sentry2.png)  



!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S10163-00619-31891-90072" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_Card_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**Face$^*$**</font>

!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S55040-42021-00265-41217" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_Face_Sentry2.hex)*</font>

### <FONT COLOR=#AA0000>**20Class$^*$**</font>

!!! Example ""
    <font size="5">*<a href="https://makecode.microbit.org/S87432-33763-07827-68388" target="_blank">Enlace al proyecto en MakeCode</a>* **-//-** *[Descarga del fichero hexadecimal](../img/sentry2/MC/microbit-Ej_20class_Sentry2.hex)*</font>
