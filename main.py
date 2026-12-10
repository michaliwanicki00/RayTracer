from pyglm import glm
from RayTracer.lights import DirectionLight
from RayTracer.objects import *
from RayTracer.camera import Camera
from PIL import Image


if __name__ == '__main__':

    camera = Camera()
    visible = []

    m1 = Material(glm.vec3(0.5,1,0.5), glm.vec3(0.3,0.3,0.3),1)
    m2 = Material(glm.vec3(0.5,0.5,1), glm.vec3(1,1,1),25)

    # visible.append(Plane(m1,glm.normalize(glm.vec3(0,1,0)),-5))
    visible.append(Sphere(m1,glm.vec3(0,0,-4),1))
    visible.append(Sphere(m2,glm.vec3(1,-2,-5),3))

    lights = DirectionLight(glm.vec3(1, 1, 1),glm.vec3(1, 1, 1), glm.vec3(0.3, 0.3, 1))

    camera.setLight(lights)
    camera.setVisible(visible)

    pixels = camera.generatePixels()


    img = Image.fromarray(pixels)
    img.show()
    img.save("rays.png")




