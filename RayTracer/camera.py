from pyglm import glm

from RayTracer import lights
from RayTracer.lights import DirectionLight
from RayTracer.objects import Ray, Plane, Sphere
import numpy as np

class Camera:
    def __init__(self, width = 1028, height = 1028, f = 1,
                 pos : glm.vec3 = glm.vec3(0, 0, 0),
                 orientation : glm.mat3= glm.mat3(1,0,0, 0,1,0, 0,0,1)):
        self.width = width
        self.height = height
        self.f = f
        self.pos = pos
        self.orientation = orientation
        self.visible = []
        self.light = None

    def setVisible(self, visible):
        self.visible = visible

    def setLight(self, light: DirectionLight):
        self.light = light

    def genarateRay(self,i,j):
        origin = self.pos
        lb = self.pos - self.f * self.orientation[2] + self.orientation[1] - self.orientation[0]
        dx,dy = 2/self.width,2/self.height
        p0 = lb + self.orientation[0]*dx/2 + self.orientation[1]*dy/2
        direction = p0 + (i*dx)*self.orientation[0] - (j*dy)*self.orientation[1] - origin
        return Ray(origin, direction,-1)

    def generatePixels(self):
        pixels = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        for i in range(self.width):
            for j in range(self.height):
                ray = self.genarateRay(i,j)

                for v in self.visible:
                    v.intersect(ray)

                ray.reflect()

                if ray.point is not None:
                    color = self.light.shade(ray)
                    pixels[j,i,0] = 255*color.x
                    pixels[j,i,1] = 255*color.y
                    pixels[j,i,2] = 255*color.z
                else:
                    pixels[j, i, 0] = 0
                    pixels[j, i, 1] = 0
                    pixels[j, i, 2] = 0


        return pixels
