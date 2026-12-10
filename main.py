from pyglm import glm
from RayTracer.lights import DirectionLight
from RayTracer.objects import *
from RayTracer.camera import Camera
from PIL import Image


if __name__ == '__main__':

    camera = Camera()
    visible = []

    m0 = Material(glm.vec3(0.3,0.3,0.3), glm.vec3(1,1,1),100)
    m1 = Material(glm.vec3(0.1,1,0.1), glm.vec3(0.5,0.5,0.5),100)
    m2 = Material(glm.vec3(0.1,0.1,1), glm.vec3(0.5,0.5,0.5),100)
    m3 = Material(glm.vec3(1,0.1,0.1), glm.vec3(1,1,1),100)

    visible.append(Plane(m0,glm.normalize(glm.vec3(0,1,0)),-3))
    visible.append(Sphere(m1,glm.vec3(-2,0,-6),1))
    visible.append(Sphere(m2,glm.vec3(2,-1,-8),2))
    visible.append(Sphere(m3,glm.vec3(1,3,-12),4))

    lights = DirectionLight(glm.vec3(1, 1, 1),glm.vec3(1, 1, 1), glm.vec3(0.5, 0.5, 1))

    camera.setLight(lights)
    camera.setVisible(visible)

    pixels = camera.generatePixels()


    img = Image.fromarray(pixels)
    img.show()
    img.save("rays.png")




