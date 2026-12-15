from RayTracer.lights import DirectionLight, PointLight
from RayTracer.objects import *
from RayTracer.camera import Camera
from PIL import Image

from RayTracer.scene import Scene


def createScene1():
    vis = []
    lights = []
    m00 = Material(glm.vec3(0,0,0), glm.vec3(1,1,1),350)
    m0 = Material(glm.vec3(0.3,0.3,0.4), glm.vec3(1,1,1),100)
    m1 = Material(glm.vec3(0.1,1,0.1), glm.vec3(0.1,0.6,0.1),100)
    m2 = Material(glm.vec3(0.1,0.1,1), glm.vec3(0.5,0.5,0.5),100)
    m3 = Material(glm.vec3(1,0.1,0.1), glm.vec3(1,0.1,0.2),300)
    vis.append(Plane(m0,glm.normalize(glm.vec3(0,1,0)),-3))
    vis.append(Sphere(m1,glm.vec3(-2,0.3,-6),1))
    vis.append(Sphere(m2,glm.vec3(2,-1,-8),2))
    vis.append(Sphere(m3,glm.vec3(1,3,-12),4))
    vis.append(Triangle(m0,glm.vec3(0,-1,-5),glm.vec3(-1,-2,-4),glm.vec3(-2,0,-5)))
    vis.append(AxisAlignedBox(m2,glm.vec3(-5,-2.5,-6), glm.vec3(-3,-0.5,-4)))

    lights.append(DirectionLight(glm.vec3(1, 1, 1), glm.vec3(1, 1, 1), glm.vec3(0, 0.5, 0)))
    lights.append(PointLight(glm.vec3(1, 1, 1), glm.vec3(1, 1, 1), glm.vec3(-1, 3, -8)))

    return Scene(vis, lights)





if __name__ == '__main__':

    top_view_camera = Camera(pos = glm.vec3(0,9,-8),orientation=glm.mat3(2,0,0, 0,0,1, 0,1,0))
    camera_rotated = Camera(orientation=glm.mat3(1,-1,0, 1,1,0, 0,0,1))
    camera = Camera()

    camera.setScene(createScene1())

    pixels = camera.generatePixels()

    img = Image.fromarray(pixels)
    img.show()
    img.save("rays.png")




