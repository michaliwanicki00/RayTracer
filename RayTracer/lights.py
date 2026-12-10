from pyglm import glm
from dataclasses import dataclass
from RayTracer.objects import Visible, Ray
from abc import ABC, abstractmethod

class Light:
    @abstractmethod
    def shade(self, ray: Ray) -> glm.vec3:
        ...


@dataclass
class DirectionLight(Light):
    I_d: glm.vec3
    I_s: glm.vec3
    direction: glm.vec3

    def diffuse(self,ray: Ray):
        self.direction = glm.normalize(self.direction)
        p = ray.point
        if glm.dot(self.direction, p.normal) > 0:
            return p.k_d * self.I_d * glm.dot(self.direction,p.normal)
        return glm.vec3(0,0,0)

    def spectral(self, ray: Ray):
        self.direction = glm.normalize(self.direction)
        if glm.dot(self.direction, glm.normalize(ray.direction)) > 0:
            return ray.point.k_s * self.I_s * glm.dot(self.direction,glm.normalize(ray.direction))**ray.point.shininess
        return glm.vec3(0,0,0)

    def shade(self, ray: Ray):
        c = self.diffuse(ray) + self.spectral(ray)
        for i in range(3):
            if c[i] > 1:
                c[i] = 1
        return c

