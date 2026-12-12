import math
from OpenGL.GL import *
from OpenGL.GLU import *

OUTER_PLANETS = {
    "Jupiter": {"orbit_radius": 11.0, "size": 1.6, "orbit_speed": 0.4,
                "spin_speed": 2.0, "color": (0.85, 0.65, 0.45)},
    "Saturn":  {"orbit_radius": 15.5, "size": 1.3, "orbit_speed": 0.3,
                "spin_speed": 1.8, "color": (0.92, 0.82, 0.55)},
    "Uranus":  {"orbit_radius": 20.0, "size": 0.9, "orbit_speed": 0.2,
                "spin_speed": 1.4, "color": (0.55, 0.85, 0.92)},
    "Neptune": {"orbit_radius": 24.5, "size": 0.85, "orbit_speed": 0.15,
                "spin_speed": 1.3, "color": (0.25, 0.45, 0.95)},
}

_quadric = None


def _get_quadric():
    global _quadric
    if _quadric is None:
        _quadric = gluNewQuadric()
    return _quadric


def draw_sphere(radius, slices=32, stacks=32):
    gluSphere(_get_quadric(), radius, slices, stacks)


def get_planet_position(name, time_value):
    data = OUTER_PLANETS[name]
    angle = time_value * data["orbit_speed"]
    return (data["orbit_radius"] * math.cos(angle),
            0.0,
            data["orbit_radius"] * math.sin(angle))


def get_saturn_position(time_value):
    return get_planet_position("Saturn", time_value)


def draw_outer_planets(time_value):
    for name, data in OUTER_PLANETS.items():
        x, y, z = get_planet_position(name, time_value)
        size = data["size"]
        r, g, b = data["color"]

        glPushMatrix()
        glTranslatef(x, y, z)

        spin_angle = (time_value * data["spin_speed"] * 50.0) % 360.0
        glRotatef(spin_angle, 0.0, 1.0, 0.0)

        glColor3f(r, g, b)
        draw_sphere(size)

        glColor3f(r * 0.4, g * 0.4, b * 0.4)
        glPushMatrix()
        glTranslatef(size * 0.95, 0.0, 0.0)
        draw_sphere(size * 0.15, 12, 12)
        glPopMatrix()

        glPopMatrix()

    return get_saturn_position(time_value)