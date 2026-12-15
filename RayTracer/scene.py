from dataclasses import dataclass

from RayTracer.lights import Light
from RayTracer.objects import Visible


@dataclass
class Scene:
    visible: list[Visible]
    lights: list[Light]

