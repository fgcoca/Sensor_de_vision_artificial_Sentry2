# Ejemplo de AprilTags
#
# Ejemplo demostrativo del uso de AprilTags en CanMV

import sensor, image, time, math
from time import sleep
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QQVGA) # Si la resolución es mayor, nos quedamos sin memoria
sensor.skip_frames(time = 2000)
sensor.set_auto_gain(False)  # Esta función debe desactivarse para evitar que el procesamiento de imágenes
sensor.set_auto_whitebal(False)
clock = time.clock()

# El código apriltag admite hasta 3 familias de etiquetas  (version Consumer) que pueden procesarse simultáneamente.
# El objeto etiquetado devuelto tendrá su familia etiquetada y su id dentro de la familia etiquetada

tag_families = 0
tag_families |= image.TAG16H5
tag_families |= image.TAG25H9
tag_families |= image.TAG36H11

def family_name(tag):
    if(tag.family() == image.TAG16H5):
        return "TAG16H5"
    if(tag.family() == image.TAG25H9):
        return "TAG25H9"
    if(tag.family() == image.TAG36H11):
        return "TAG36H11"

while(True):
    clock.tick()
    img = sensor.snapshot()
    for tag in img.find_apriltags(families=tag_families): # Si no se indica ninguna familia, por defecto TAG36H11
        img.draw_rectangle(tag.rect(), color = (255, 0, 0))
        img.draw_cross(tag.cx(), tag.cy(), color = (0, 255, 0))
        print_args = (family_name(tag), tag.id(), (180 * tag.rotation()) / math.pi)
        print("Familia Apriltag %s, ID de la tarjeta %d, rotacion %f (grados)" % print_args)
    sleep(3)
   # print(clock.fps())
