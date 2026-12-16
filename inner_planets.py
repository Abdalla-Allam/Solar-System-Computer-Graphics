import math

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


PLANETS = {
    "Mercury": {
        "radius": 0.25,
        "orbit_radius": 3.0,
        "orbit_speed": 47.0,
        "spin_speed": 30.0,
        "color": (0.62, 0.60, 0.58)
    },

    "Venus": {
        "radius": 0.45,
        "orbit_radius": 4.5,
        "orbit_speed": 35.0,
        "spin_speed": -12.0,
        "color": (0.90, 0.72, 0.38)
    },

    "Earth": {
        "radius": 0.50,
        "orbit_radius": 6.2,
        "orbit_speed": 29.0,
        "spin_speed": 120.0,
        "color": (0.20, 0.45, 0.85)
    },

    "Mars": {
        "radius": 0.35,
        "orbit_radius": 8.0,
        "orbit_speed": 24.0,
        "spin_speed": 110.0,
        "color": (0.80, 0.33, 0.20)
    }
}


_quadric = None


def _get_quadric():

    global _quadric

    if _quadric is None:

        _quadric = gluNewQuadric()

        gluQuadricNormals(_quadric, GLU_SMOOTH)

    return _quadric


def draw_planet(x, y, z, radius, color, spin_angle, tilt=0.0):

    glPushMatrix()

    glTranslatef(x, y, z)

    glRotatef(spin_angle, 0, 1, 0)

    glColor3f(*color)

    gluSphere(_get_quadric(), radius, 32, 32)

    glDisable(GL_LIGHTING)

    glColor3f(0.1, 0.1, 0.1)

    glPushMatrix()

    glTranslatef(radius * 0.98, 0, 0)

    gluSphere(_get_quadric(), radius * 0.12, 8, 8)

    glPopMatrix()

    glEnable(GL_LIGHTING)

    glPopMatrix()


def draw_orbit_ring(orbit_radius):

    glDisable(GL_LIGHTING)

    glColor3f(0.3, 0.3, 0.35)

    glBegin(GL_LINE_LOOP)

    for i in range(120):

        angle = 2 * math.pi * i / 120

        glVertex3f(
            orbit_radius * math.cos(angle),
            0,
            orbit_radius * math.sin(angle)
        )

    glEnd()

    glEnable(GL_LIGHTING)


def draw_inner_planets(time_value):

    for planet in PLANETS.values():

        orbit_angle = math.radians(
            planet["orbit_speed"] * time_value
        )

        x = planet["orbit_radius"] * math.cos(orbit_angle)

        z = planet["orbit_radius"] * math.sin(orbit_angle)

        spin_angle = planet["spin_speed"] * time_value

        draw_orbit_ring(planet["orbit_radius"])

        draw_planet(
            x,
            0.0,
            z,
            planet["radius"],
            planet["color"],
            spin_angle
        )
