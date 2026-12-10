from dataclasses import dataclass
from pyglm import glm
from math import sqrt
from abc import ABC, abstractmethod

from pyglm.glm import reflect


@dataclass
class Ray:
    origin: glm.vec3
    direction: glm.vec3
    t: float
    color: glm.vec3
    normal: glm.vec3
    lighted: bool = False
    colorReflected: glm.vec3 = glm.vec3(1,1,1)

    def reflect(self):
        self.normal = glm.normalize(self.normal)
        if self.t < 0: return
        p = self.origin + self.direction*self.t
        di = glm.normalize(self.direction)
        d = di + 2*self.normal* glm.dot(self.normal,-di)

        self.color = self.color * self.colorReflected
        self.origin = p + 1e-2 * d
        self.direction = d
        self.t = -1


@dataclass
class Visible:
    color: glm.vec3

    @abstractmethod
    def intersect(self, ray: Ray) -> bool:
        ...


@dataclass
class Plane(Visible):
    n: glm.vec3
    D: float

    def intersect(self, ray: Ray) -> bool:
        if glm.dot(ray.direction,self.n) == 0:
            return False
        if (self.D - glm.dot(ray.origin,self.n)) / glm.dot(ray.direction,self.n) < 0:
            return False
        newt = (self.D - glm.dot(ray.origin,self.n)) / glm.dot(ray.direction,self.n)
        if newt < 0 or (newt > ray.t and ray.t >= 0):
            return False

        ray.t = newt
        ray.colorReflected = self.color
        ray.normal = glm.normalize(self.n)
        return True



@dataclass
class Sphere(Visible):
    c: glm.vec3
    R: float

    def intersect(self, ray: Ray) -> bool:
        origin = ray.origin - self.c
        a = glm.dot(ray.direction,ray.direction)
        b = 2*glm.dot(ray.direction,origin)
        c = glm.dot(origin,origin) - self.R
        delta = b**2 - 4*a*c
        t = -1
        if delta < 0:
            return False
        if delta == 0:
            t = -b/2*a
        if delta > 0:
            t0 = (-b-sqrt(delta))/(2*a)
            t1 = (-b+sqrt(delta))/(2*a)
            if t0 >= 0:
                if t1 >= 0:
                    t = min(t0,t1)
                else:
                    t = t0
            else:
                t = t1

        if t < 0 or (t > ray.t and ray.t >= 0):
            return False

        ray.t = t
        ray.colorReflected = self.color
        ray.normal = glm.normalize(ray.origin + ray.direction * ray.t - self.c)
        return True