from pyglm import glm
from dataclasses import dataclass
from RayTracer.objects import Visible, Ray
from abc import ABC, abstractmethod

class Light:
    @abstractmethod
    def shade(self, ray: Ray) -> glm.vec3:
        ...

    @abstractmethod
    def isInShadow(self, ray: Ray, visible: list[Visible]) -> Ray:
        ...

@dataclass
class PhongLight(Light):
    I_d: glm.vec3
    I_s: glm.vec3
    pos: glm.vec3

    @abstractmethod
    def diffuse(self, ray: Ray) -> glm.vec3:
        ...

    @abstractmethod
    def spectral(self, ray: Ray) -> glm.vec3:
        ...

    def shade(self, ray: Ray):
        c = self.diffuse(ray) + self.spectral(ray)
        for i in range(3):
            if c[i] > 1:
                c[i] = 1
        return c

@dataclass
class DirectionLight(PhongLight):
    def diffuse(self,ray: Ray):
        pos = glm.normalize(self.pos)
        p = ray.point
        if glm.dot(pos, p.normal) > 0:
            return p.k_d * self.I_d * glm.dot(pos, p.normal)
        return glm.vec3(0,0,0)

    def spectral(self, ray: Ray):
        pos = glm.normalize(self.pos)
        if glm.dot(pos, glm.normalize(ray.direction)) > 0:
            return ray.point.k_s * self.I_s * glm.dot(pos, glm.normalize(ray.direction))**ray.point.shininess
        return glm.vec3(0,0,0)

    def isInShadow(self, ray: Ray, visible: list[Visible]):
        r =  Ray(ray.origin, self.pos, -1)
        for v in visible:
            v.intersect(r)
        return r.t >= 0



@dataclass
class PointLight(PhongLight):
    def diffuse(self,ray: Ray):
        direction = glm.normalize(self.pos - ray.origin)
        p = ray.point
        if glm.dot(direction, p.normal) > 0:
            return p.k_d * self.I_d * glm.dot(direction,p.normal)
        return glm.vec3(0,0,0)

    def spectral(self, ray: Ray):
        direction = glm.normalize(self.pos - ray.origin)
        if glm.dot(direction, glm.normalize(ray.direction)) > 0:
            return ray.point.k_s * self.I_s * glm.dot(direction,glm.normalize(ray.direction))**ray.point.shininess
        return glm.vec3(0,0,0)

    def isInShadow(self, ray: Ray, visible: list[Visible]):
        r = Ray(ray.origin, self.pos-ray.origin, -1)
        for v in visible:
            v.intersect(r)

        return 0 <= r.t < 1



