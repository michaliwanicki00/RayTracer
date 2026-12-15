from pyglm import glm

from RayTracer.lights import Light
from RayTracer.objects import Ray, Plane, Sphere
import numpy as np

from RayTracer.scene import Scene


class Camera:
    def __init__(self, width = 1028, height = 1028, f = 1,
                 pos : glm.vec3 = glm.vec3(0, 0, 0),
                 orientation : glm.mat3= glm.mat3(1,0,0, 0,1,0, 0,0,1), maxReflections = 10, scene: Scene = None):
        self.width = width
        self.height = height
        self.f = f
        self.pos = pos
        self.orientation = orientation
        self.orientation[0] = glm.normalize(orientation[0])
        self.orientation[1] = glm.normalize(orientation[1])
        self.orientation[2] = glm.normalize(orientation[2])
        self.maxReflections = maxReflections
        self.scene = scene


    def setScene(self, scene: Scene):
        self.scene = scene

    def genarateRay(self,i,j):
        origin = self.pos
        lb = self.pos - self.f * self.orientation[2] + self.orientation[1] - self.orientation[0]
        dx,dy = 2/self.width,2/self.height
        p0 = lb + self.orientation[0]*dx/2 + self.orientation[1]*dy/2
        direction = p0 + (i*dx)*self.orientation[0] - (j*dy)*self.orientation[1] - origin
        return Ray(origin, direction,-1)

    def generatePixels(self):
        pixels = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        if self.scene is not None:
            for i in range(self.width):
                for j in range(self.height):
                    ray = self.genarateRay(i,j)

                    color = glm.vec3(0,0,0)
                    last_k_s = glm.vec3(1,1,1)
                    for r in range(self.maxReflections):
                        if glm.length(last_k_s) == 0: break
                        for v in self.scene.visible:
                            v.intersect(ray)
                        ray.reflect()
                        if ray.point is not None:
                            for light in self.scene.lights:
                                if not light.isInShadow(ray, self.scene.visible):
                                    color += last_k_s*light.shade(ray)

                            last_k_s = ray.point.k_s
                            ray.point = None
                        else: break

                    for c in range(3):
                        if color[c] > 1: color = color/color[c]
                    pixels[j,i,0] = 255*color.x
                    pixels[j,i,1] = 255*color.y
                    pixels[j,i,2] = 255*color.z


        return pixels
