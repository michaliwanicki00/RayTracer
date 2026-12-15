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
        t = (self.D - glm.dot(ray.origin,self.n)) / glm.dot(ray.direction,self.n)

        if t < 0 or (t > ray.t >= 0):
            return False

        n:glm.vec3 = glm.normalize(self.n)
        if glm.dot(n,ray.direction) > 0: n = -n
        p = PointProperties(n, self.material.shininess, self.material.k_d, self.material.k_s)

        ray.t = t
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

@dataclass
class Triangle(Visible):
    v0: glm.vec3
    v1: glm.vec3
    v2: glm.vec3

    def intersect(self, ray: Ray) -> bool:
        a = self.v0
        b = self.v1
        c = self.v2
        o = ray.origin
        d = ray.direction

        m = glm.mat3(a.x - b.x, a.y - b.y, a.z - b.z, a.x - c.x, a.y - c.y, a.z - c.z, d.x, d.y, d.z)
        if glm.determinant(m) == 0: return False
        mInvT = glm.transpose(glm.inverse(m))
        y = glm.vec3(a.x-o.x,a.y-o.y,a.z-o.z)
        beta = glm.dot(mInvT[0],y)
        gamma = glm.dot(mInvT[1],y)
        t = glm.dot(mInvT[2],y)

        if beta + gamma > 1 or beta < 0 or gamma < 0: return False
        if t < 0 or (t > ray.t >= 0): return False

        ray.t = t

        n = glm.normalize(glm.cross(b-a,c-a))

        if glm.dot(n, ray.direction) > 0: n = -n

        p = PointProperties(glm.normalize(n),
                            self.material.shininess, self.material.k_d, self.material.k_s)
        ray.point = p

        return True

@dataclass
class AxisAlignedBox(Visible):
    vmin: glm.vec3
    vmax: glm.vec3

    def intersect(self, ray: Ray) -> bool:
        if ray.direction.x == 0:
            ray.direction.x = 1e-5
        if ray.direction.y == 0:
            ray.direction.y = 1e-5
        if ray.direction.z == 0:
            ray.direction.z = 1e-5

        txmin = (self.vmin.x - ray.origin.x) / ray.direction.x
        txmax = (self.vmax.x - ray.origin.x) / ray.direction.x

        tymin = (self.vmin.y - ray.origin.y) / ray.direction.y
        tymax = (self.vmax.y - ray.origin.y) / ray.direction.y

        tzmin = (self.vmin.z - ray.origin.z) / ray.direction.z
        tzmax = (self.vmax.z - ray.origin.z) / ray.direction.z

        txin = min(txmin, txmax)
        txout = max(txmin, txmax)
        tyin = min(tymin, tymax)
        tyout = max(tymin, tymax)
        tzin = min(tzmin, tzmax)
        tzout = max(tzmin, tzmax)

        tin = max(txin, tyin, tzin)
        tout = min(txout, tyout, tzout)

        if tin > tout or tout < 0: return False


        if tin >=0:
            if tin < 0 or (tin > ray.t >= 0): return False
            ray.t = tin
            n = glm.vec3(0, 0, 1)
            if txin > tyin and txin > tzin:
                n = glm.vec3(1, 0, 0)
            elif tyin > txin and tyin > tzin:
                n = glm.vec3(0, 1, 0)

            p = PointProperties(n, self.material.shininess, self.material.k_d, self.material.k_s)
            ray.point = p
        else:
            if tout < 0 or (tout > ray.t >= 0): return False
            ray.t = tout
            n = glm.vec3(0, 0, 1)
            if txout < tyout and txout < tzout:
                n = glm.vec3(1, 0, 0)
            elif tyout < txout and tyin < tzout:
                n = glm.vec3(0, 1, 0)

            p = PointProperties(n, self.material.shininess, self.material.k_d, self.material.k_s)
            ray.point = p


        return True
