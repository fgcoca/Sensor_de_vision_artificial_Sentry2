import sensor, image, time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QQVGA)
sensor.skip_frames(10)
while(True):
    img = sensor.snapshot()
    img.draw_line((20, 30, 40, 50), color=(255,200,0))
    img.draw_line((10, 45, 40, 70), color=(255,0,0))
    img.draw_rectangle((60, 30, 81, 61), color=(0,0,255))
    img.draw_circle(20, 90, 10, color=(0,255,0))
    img.draw_cross(100,60,size=5, color=(255,255,0))
    img.draw_string(10,10, "Ejemplo de dibujo", color=(255,255,255))
