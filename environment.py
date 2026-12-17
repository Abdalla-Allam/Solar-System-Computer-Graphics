import math
import random

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

DEFAULT_ORBIT_RADII = [4.0, 6.0, 8.5, 11.0, 15.0, 19.0, 23.0, 27.0]
_orbit_radii = list(DEFAULT_ORBIT_RADII)
_stars = []


def _generate_stars(count=500, min_r=70.0, max_r=110.0, seed=42):
    rng = random.Random(seed)
    stars = []
    for _ in range(count):
        
        u = rng.uniform(-1.0, 1.0)
        theta = rng.uniform(0.0, 2.0 * math.pi)
        r = rng.uniform(min_r, max_r)

        s = math.sqrt(max(0.0, 1.0 - u * u))
        x = r * s * math.cos(theta)
        y = r * u
        z = r * s * math.sin(theta)

        brightness = rng.uniform(0.4, 1.0)
        stars.append((x, y, z, brightness))
    return stars


def setup_environment(orbit_radii=None, star_count=500, star_seed=42):
    global _orbit_radii, _stars

    glClearColor(0.0, 0.0, 0.03, 1.0)
    glEnable(GL_DEPTH_TEST)

    _orbit_radii = list(orbit_radii) if orbit_radii is not None else list(DEFAULT_ORBIT_RADII)
    _stars = _generate_stars(count=star_count, seed=star_seed)


def _draw_stars():
    glDepthMask(GL_FALSE)
    glPointSize(1.5)
    glBegin(GL_POINTS)
    for x, y, z, b in _stars:
        glColor3f(b, b, b)
        glVertex3f(x, y, z)
    glEnd()
    glDepthMask(GL_TRUE)


def _draw_orbits():
    glLineWidth(1.0)
    glColor3f(0.35, 0.4, 0.5)
    segments = 64

    for r in _orbit_radii:
        glBegin(GL_LINE_LOOP)
        for i in range(segments):
            angle = 2.0 * math.pi * i / segments
            glVertex3f(r * math.cos(angle), 0.0, r * math.sin(angle))
        glEnd()


def draw_environment(show_orbits=True, show_stars=True):
    if not _stars:
        setup_environment()

    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    if show_stars:
        _draw_stars()
    if show_orbits:
        _draw_orbits()

    glEnable(GL_LIGHTING)