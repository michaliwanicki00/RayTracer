from pyglm import glm
from RayTracer.objects import Ray, Plane, Sphere
from RayTracer.camera import Camera
import numpy as np
from PIL import Image


if __name__ == '__main__':

    camera = Camera()
    visible = []
    visible.append(Plane(glm.vec3(67,67,67),glm.normalize(glm.vec3(0,-1,0)),5))
    visible.append(Sphere(glm.vec3(122,22,22),glm.vec3(3,0.5,-10),1))
    camera.setVisible(visible)

    pixels = camera.generatePixels()


    img = Image.fromarray(pixels)
    img.show()
    img.save("rays.png")




