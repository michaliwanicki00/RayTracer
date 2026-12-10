from pyglm import glm
from RayTracer.lights import DiffuseLight
from RayTracer.objects import Ray, Plane, Sphere
from RayTracer.camera import Camera
from PIL import Image


if __name__ == '__main__':

    camera = Camera()
    visible = []
    visible.append(Plane(glm.vec3(0.5,0.5,0.5),glm.normalize(glm.vec3(0,1,0)),-5))
    visible.append(Sphere(glm.vec3(0.5,0.1,0.1),glm.vec3(3,0.5,-10),1))

    lights = [DiffuseLight(glm.vec3(1,1,1),glm.vec3(0,-1,-1))]

    camera.setLights(lights)
    camera.setVisible(visible)

    pixels = camera.generatePixels()


    img = Image.fromarray(pixels)
    img.show()
    img.save("rays.png")




