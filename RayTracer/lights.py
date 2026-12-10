from pyglm import glm
from dataclasses import dataclass
from RayTracer.objects import Visible, Ray
from abc import ABC, abstractmethod

class Light:
    @abstractmethod
    def intersect(self, ray: Ray) -> bool:
        ...


@dataclass
class DiffuseLight(Light):
    color: glm.vec3
    direction: glm.vec3

    def intersect(self, ray: Ray) -> bool:

        if glm.dot(-ray.direction, glm.normalize(self.direction)) and glm.dot(-ray.normal, glm.normalize(self.direction)) > 0:
            ray.lighted = True
            ray.color = self.color* ray.color*glm.dot(-ray.normal, glm.normalize(self.direction))
            return True
        return False