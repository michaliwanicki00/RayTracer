from dataclasses import dataclass
from pyglm import glm
from math import sqrt
from abc import ABC, abstractmethod

from pyglm.glm import reflect
@dataclass
class PointProperties:
    normal: glm.vec3
    shininess: float= 1
    k_d: glm.vec3 = glm.vec3(1, 1, 1)
    k_s: glm.vec3 = glm.vec3(1, 1, 1)


@dataclass
class Ray:
    origin: glm.vec3
    direction: glm.vec3
    t: float
    dist = 0
    point: PointProperties = None

    def reflect(self):
        if self.point is None: return
        self.point.normal = glm.normalize(self.point.normal)
        p = self.origin + self.direction*self.t
        di = glm.normalize(self.direction)
        d = di + 2*self.point.normal* glm.dot(self.point.normal,-di)

        self.dist += glm.length(self.origin - p)
        self.origin = p + 1e-2 * d
        self.direction = d
        self.t = -1

@dataclass
class Material:
    k_d: glm.vec3
    k_s: glm.vec3
    shininess: float

@dataclass
class Visible:
    material: Material
    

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

        p = PointProperties(glm.normalize(self.n),self.material.shininess, self.material.k_d, self.material.k_s)

        ray.t = newt
        ray.point = p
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

        if t < 0 or (t > ray.t >= 0):
            return False
        ray.t = t

        n:glm.vec3 = ray.origin + ray.direction * ray.t - self.c
        p = PointProperties(glm.normalize(n),
                            self.material.shininess, self.material.k_d, self.material.k_s)

        ray.point = p
        return True