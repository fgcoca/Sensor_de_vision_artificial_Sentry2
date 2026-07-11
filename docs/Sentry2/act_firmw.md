## <FONT COLOR=#007575>**Descarga**</font>

!!! Failure "¡CUIDADO, ERROR!"
    Si por algún motivo encuentras este enlace con la versión 2.2.1 del firmware y Sentry2 muestra en su parte superior una versión posterior, por ejemplo 2.3.1:

    [Página de descarga del firmware](https://tosee.readthedocs.io/en/latest/Sentry2/Download/index.html#chapter-download-firmware-index)

    Y procedes haciendo clic sobre **download** de la versión "Consumer":

    

    ![Descarga del firmware](../img/sentry2/descargas.png)  

    

    Se descargará el archivo:

    "*vs_main_sentry_k210_v2_2_1_20220720_consumer_e.kfpkg*"

    !!! Warning "FUNCIONAMIENTO ANORMAL"
        Si procedemos como veremos a continuación y actualizamos el firmware, la cámara funcionará anormalmente, porque el firmware que contiene ese archivo no soporta el nuevo sensor de la cámara. Lo usual es que se muestre una pantalla como la siguiente y no se pueda pasar de ahí:

        

        ![Trabajo anormal de Sentry2](../img/sentry2/trab_anormal.png)  

        

La descarga debes hacerla desde los enlaces proporcionados en la página siguiente (En Chino):

**[Descarga del firmware de fábrica](https://aitosee.yuque.com/r/organizations/homepage)**



![Descarga del firmware de fábrica](../img/sentry2/descargasOK.png)  



## <FONT COLOR=#007575>**Instrucciones**</font>
<FONT COLOR=#FF0000>**&#x24f5;**</font> Para el flasheo del firmware tenemos que descargar e instalar el software adecuado. En este caso se va a utilizar [kflash v1.8.1](https://github.com/sipeed/kflash_gui/releases) de [Sipeed](https://sipeed.com/), una plataforma AIoT de hardware de código abierto. Para el trabajo en Linux utilizaré, por ejemplo, un AppImage.

<FONT COLOR=#FF0000>**&#x24f6;**</font> Si resulta necesario se deben descargar e instalar los [drivers USB](https://tosee.readthedocs.io/en/latest/Sentry2/Download/index.html#chapter-download-third-party-index).



![Descarga driver USB](../img/sentry2/descargasdriver.png)  



<FONT COLOR=#FF0000>**&#x24f7;**</font> Una vez completados los pasos anteriores es momento de conectar Sentry2 al ordenador mediante un cable USB tipo C.

<FONT COLOR=#FF0000>**&#x24f8;**</font> Es momento de ejecutar el programa kflas_gui y establecer parámetros:

* **Paso 1:** Selecciona el archivo de firmware a flashear. En el ejemplo: *vs_main_sentry_k210_v2_5_3_20250408_consumer_e.kfpkg*.
* **Paso 2:** Selecciona el número de puerto correspondiente. Si hay varios dispositivos USB conectados hay que identificar el puerto asignado por el sistema conectando y desconectando el módulo.
* **Paso 3:** Clic sobre el botón **"Download"**.



![Configuración de kflash](../img/sentry2/conf_kflash.png)  



Después de hacer clic en el botón "Descargar", verás la imagen que se muestra a continuación y, si no se inicia el flasheo por si solo, haz clic verticalmente en el joystick durante unos 2 segundos para iniciar la descarga.



![Inicio de la descarga](../img/sentry2/ini_flasheo.png)  



!!! Note "NOTA:"
    Si dejamos transcurrir el tiempo sin hacer nada "kflash_gui" mostrará el siguiente mensaje de error:

    !!! Note ""

    

    ![Error en inicio flasheo](../img/sentry2/error_ini_flasheo.png)  

    

<FONT COLOR=#FF0000>**&#x24f9;**</font> Al pulsar el botón Download y accionar el joystick, la ventana pasará a mostrar la barra de progreso. Cuando la barra de progreso alcance su máximo ha finalizado la operación, el software presentará una notificación emergente con el mensaje "Download succes (Descarga correcta)".



![Error en inicio flasheo](../img/sentry2/flasheo.png)  



!!! Danger "NO BORRAR EL CHIP BAJO NINGÚN CONCEPTO"
    **NO** se debe escoger la opción que ofrece kflash_gui de borrar el programa del chip (opción "Erase"). Borrar el chip requerirá enviar el dispositivo al servicio técnico.

    !!! Danger ""

    

    ![No ejecutar nunca](../img/sentry2/NO_erase.png)  

    

<FONT COLOR=#FF0000>**&#x24fa;**</font> Una vez completada la actualización, reinicia el dispositivo para asegurarte de que el nuevo firmware se ha cargado y funciona correctamente.

!!! Note "AVISO"
    Es muy probable que tras la actualización Sentry2 esté en Chino y tengas que recurrir a la información dada en [Inicio rápido](https://fgcoca.github.io/GuiasFundamentales/Sentry2/contSentry2/#inicio-rapido)
