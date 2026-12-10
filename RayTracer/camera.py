from pyglm import glm
from RayTracer.objects import Ray, Plane, Sphere
import numpy as np
from PIL import Image

class Camera:
    def __init__(self, width = 1028, height = 1028, f = 1,
                 pos : glm.vec3 = glm.vec3(0, 0, 0), direction : glm.vec3= glm.vec3(0, 0, -1)):
        self.width = width
        self.height = height
        self.f = f
        self.pos = pos
        self.direction = direction
        self.visible = []

    def setVisible(self, visible):
        self.visible = visible

    def genarateRay(self,i,j):
        return Ray(glm.vec3(0, 0, 0),glm.vec3(0.5 - i/(self.width-1),0.5- j/(self.height-1),-self.f),-1,glm.vec3(255,255,255))

    def generatePixels(self):
        pixels = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        for i in range(self.width):
            for j in range(self.height):
                ray = self.genarateRay(i,j)
                for v in self.visible:
                    v.intersect(ray)

                    pixels[j,i,0] = ray.color.x
                    pixels[j,i,1] = ray.color.y
                    pixels[j,i,2] = ray.color.z

        return pixels
