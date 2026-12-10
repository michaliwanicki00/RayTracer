from dataclasses import dataclass
from pyglm import glm
from math import sqrt

@dataclass
class Ray:
    origin: glm.vec3
    direction: glm.vec3
    t: float
    color: glm.vec3

@dataclass
class Visible:
    color: glm.vec3

@dataclass
class Plane(Visible):
    n: glm.vec3
    D: float

    def intersect(self, ray: Ray) -> bool:
        ot = ray.t
        if glm.dot(ray.direction,self.n) == 0:
            return False
        if (self.D - glm.dot(ray.origin,self.n)) / glm.dot(ray.direction,self.n) < 0:
            return False
        ray.t = (self.D - glm.dot(ray.origin,self.n)) / glm.dot(ray.direction,self.n)
        if ot >= 0 and ot < ray.t:
            ray.t = ot
        else:
            ray.color = self.color
        return ray.t > 0


@dataclass
class Sphere(Visible):
    c: glm.vec3
    R: float

    def intersect(self, ray: Ray) -> bool:
        ot = ray.t
        origin = ray.origin - self.c
        a = glm.dot(ray.direction,ray.direction)
        b = 2*glm.dot(ray.direction,origin)
        c = glm.dot(origin,origin) - self.R
        delta = b**2 - 4*a*c
        if delta < 0: return False
        if delta == 0:
            t = -b/(2*a)
            if t < 0: return False
            ray.t = t
        else:
            t0 = -b-sqrt(delta)/(2*a)
            t1 = -b+sqrt(delta)/(2*a)
            if t0 >= 0 and t0<=t1:
                ray.t = t0
            elif t1 >= 0 and t1<=t0:
                ray.t = t1
            elif t0 >= 0:
                ray.t = t0
            elif t1 >= 0:
                ray.t = t1
            else:
                return False

        if ot >= 0 and ot < ray.t:
            ray.t = ot
        else:
            ray.color = self.color
        return ray.t > 0

        return True

