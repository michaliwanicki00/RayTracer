import unittest
from locale import normalize

from RayTracer.objects import Ray
from pyglm import glm

class MyTestCase(unittest.TestCase):
    def testReflect(self):
        ray = Ray(glm.vec3(0,1,0), glm.vec3(1,-1,0),2, glm.vec3(1,0,1),glm.vec3(0,1,0))
        ray.reflect()
        self.assertAlmostEqual(1, glm.dot(ray.direction,glm.normalize(glm.vec3(1,1,0))),5)


if __name__ == '__main__':
    unittest.main()
