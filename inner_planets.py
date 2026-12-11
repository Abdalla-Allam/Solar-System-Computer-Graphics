import math
import sys
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


# ---------------------------------------------------------------------------
# Planet data
# orbit_radius / orbit_speed / spin_speed are the numbers I'm . Change them here only.
# orbit_speed = degrees per unit of time_value, spin_speed = same idea.
# ---------------------------------------------------------------------------
PLANETS = [
    {"name": "Mercury", "radius": 0.25, "orbit_radius": 3.0,
     "orbit_speed": 47.0, "spin_speed": 30.0,  "color": (0.62, 0.60, 0.58)},
    {"name": "Venus",   "radius": 0.45, "orbit_radius": 4.5,
     "orbit_speed": 35.0, "spin_speed": -12.0, "color": (0.90, 0.72, 0.38)},  # spins backwards
    {"name": "Earth",   "radius": 0.50, "orbit_radius": 6.2,
     "orbit_speed": 29.0, "spin_speed": 120.0, "color": (0.20, 0.45, 0.85)},
    {"name": "Mars",    "radius": 0.35, "orbit_radius": 8.0,
     "orbit_speed": 24.0, "spin_speed": 110.0, "color": (0.80, 0.33, 0.20)},
]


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

    # small dark dot on the equator, otherwise a plain sphere looks like it isn't rotating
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
        a = 2 * math.pi * i / 120
        glVertex3f(orbit_radius * math.cos(a), 0, orbit_radius * math.sin(a))
    glEnd()
    glEnable(GL_LIGHTING)


def draw_inner_planets(time_value):

    for planet in PLANETS:

        orbit_angle = math.radians(planet["orbit_speed"] * time_value)
        x = planet["orbit_radius"] * math.cos(orbit_angle)
        z = planet["orbit_radius"] * math.sin(orbit_angle)

        spin_angle = planet["spin_speed"] * time_value

        draw_orbit_ring(planet["orbit_radius"])
        draw_planet(x, 0.0, z, planet["radius"], planet["color"], spin_angle)


"""دة اخر حاجة المفروض اعملها غير من اول هنا"""

_t = 0.0
_cam_angle = 25.0


def _setup_lighting():
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    glLightfv(GL_LIGHT0, GL_AMBIENT, (0.25, 0.25, 0.25, 1.0))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.0, 1.0, 0.95, 1.0))


def _display():
    glClearColor(0.02, 0.02, 0.06, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(0, 12, 18,   0, 0, 0,   0, 1, 0)
    glRotatef(_cam_angle, 0, 1, 0)

    # light sits at the Sun
    glLightfv(GL_LIGHT0, GL_POSITION, (0.0, 0.0, 0.0, 1.0))

    # temporary stand-in Sun (the real one belongs to someone else)
    glDisable(GL_LIGHTING)
    glColor3f(1.0, 0.9, 0.2)
    gluSphere(_get_quadric(), 1.2, 32, 32)
    glEnable(GL_LIGHTING)

    draw_inner_planets(_t)

    glutSwapBuffers()


def _reshape(w, h):
    h = max(h, 1)
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, w / h, 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)


def _tick(_value):
    global _t
    _t += 0.016          # roughly 60 fps
    glutPostRedisplay()
    glutTimerFunc(16, _tick, 0)


def _keys(key, x, y):
    global _cam_angle
    if key == b"a":
        _cam_angle -= 5
    elif key == b"d":
        _cam_angle += 5
    elif key == b"\x1b":   # Esc
        sys.exit(0)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(900, 600)
    glutCreateWindow(b"Inner planets - test scene")

    _setup_lighting()
    glutDisplayFunc(_display)
    glutReshapeFunc(_reshape)
    glutKeyboardFunc(_keys)
    glutTimerFunc(16, _tick, 0)
    glutMainLoop()


if __name__ == "__main__":
    main()