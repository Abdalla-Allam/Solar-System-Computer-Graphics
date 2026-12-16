import math
import sys

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

from cameraa import *
from controls import *
from environment import *
from inner_planets import *
from outer_planets import *
from lighting import *
from moon import *
from sun import *


WIDTH, HEIGHT = 1200, 750

EARTH = PLANETS["Earth"]

controls = AnimationControls()

camera_keyboard = keyboard


def get_earth_position(time_value):

    angle = math.radians(EARTH["orbit_speed"] * time_value)

    radius = EARTH["orbit_radius"]

    return (
        radius * math.cos(angle),
        0.0,
        radius * math.sin(angle)
    )


def display():

    time_value = controls.update()

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    camera.apply()

    update_light_position()

    draw_environment()

    glPushAttrib(GL_LIGHTING_BIT)

    glDisable(GL_COLOR_MATERIAL)

    draw_sun(time_value)

    glPopAttrib()

    draw_inner_planets(time_value)

    earth_position = get_earth_position(time_value)

    draw_moon(*earth_position, time_value)

    saturn_position = draw_outer_planets(time_value)

    draw_saturn_rings(*saturn_position)

    glutSwapBuffers()


def update_title():

    status = "Paused" if controls.paused else "Playing"

    title = f"Solar System | {status} | {controls.speed:g}x"

    glutSetWindowTitle(title.encode("ascii"))


def keyboard(key, x, y):

    if isinstance(key, str):

        key = key.encode("utf-8")

    if not key.isascii():

        return

    if controls.handle_key(key):

        update_title()

        glutPostRedisplay()

    else:

        camera_keyboard(key, x, y)


def update(value):

    glutPostRedisplay()

    glutTimerFunc(16, update, 0)


def main():

    glutInit(sys.argv)

    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)

    glutInitWindowSize(WIDTH, HEIGHT)

    glutCreateWindow(b"Solar System")

    outer_radii = [
        p["orbit_radius"]
        for p in OUTER_PLANETS.values()
    ]

    setup_environment(orbit_radii=outer_radii)

    setup_lighting(True)

    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

    glEnable(GL_COLOR_MATERIAL)

    camera.set_perspective(WIDTH, HEIGHT)

    glutSpecialFunc(special_keyboard)

    glutReshapeFunc(reshape)

    glutKeyboardFunc(keyboard)

    glutDisplayFunc(display)

    controls.reset()

    update_title()

    glutTimerFunc(16, update, 0)

    glutMainLoop()


if __name__ == "__main__":
    main()