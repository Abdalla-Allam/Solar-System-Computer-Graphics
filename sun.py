
import math

from OpenGL.GL import (
    glBegin, glEnd, glVertex3f, glColor4f,
    glPushMatrix, glPopMatrix, glTranslatef, glRotatef, glScalef,
    glEnable, glDisable, glBlendFunc, glDepthMask,
    glMaterialfv, glMaterialf, glLightfv,
    glPushAttrib, glPopAttrib,
    GL_LINES, GL_QUADS, GL_TRIANGLES,
    GL_BLEND, GL_SRC_ALPHA, GL_ONE,
    GL_DEPTH_TEST, GL_LIGHTING, GL_LIGHT0,
    GL_FRONT_AND_BACK, GL_AMBIENT, GL_DIFFUSE, GL_SPECULAR,
    GL_EMISSION, GL_SHININESS, GL_ENABLE_BIT, GL_CURRENT_BIT,
    GL_COLOR_BUFFER_BIT, GL_DEPTH_BUFFER_BIT,
)
from OpenGL.GLU import gluNewQuadric, gluSphere, gluDeleteQuadric


SUN_RADIUS = 2.5


ROTATION_SPEED = 8.0

_quadric = None


def _get_quadric():
    
    global _quadric
    if _quadric is None:
        _quadric = gluNewQuadric()
    return _quadric


def draw_sun(time_value):
   
    quadric = _get_quadric()
    angle = (float(time_value) * ROTATION_SPEED) % 360.0

    glPushAttrib(GL_ENABLE_BIT | GL_CURRENT_BIT | GL_COLOR_BUFFER_BIT)
    glPushMatrix()

    
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)
    glDepthMask(False)

    glColor4f(1.0, 0.42, 0.05, 0.10)
    glPushMatrix()
    glScalef(1.32, 1.32, 1.32)
    gluSphere(quadric, SUN_RADIUS, 32, 24)
    glPopMatrix()

    glColor4f(1.0, 0.62, 0.12, 0.12)
    glPushMatrix()
    glScalef(1.16, 1.16, 1.16)
    gluSphere(quadric, SUN_RADIUS, 32, 24)
    glPopMatrix()

    glDepthMask(True)
    glDisable(GL_BLEND)

   
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

   
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, (0.65, 0.22, 0.02, 1.0))
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, (1.0, 0.55, 0.06, 1.0))
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, (1.0, 0.82, 0.35, 1.0))
    glMaterialfv(GL_FRONT_AND_BACK, GL_EMISSION, (0.75, 0.28, 0.015, 1.0))
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 24.0)

    glRotatef(angle, 0.0, 1.0, 0.0)
    gluSphere(quadric, SUN_RADIUS, 48, 32)

    glPopMatrix()
    glPopAttrib()


def _run_test_scene():
    
    import pygame
    from pygame.locals import DOUBLEBUF, OPENGL
    from OpenGL.GL import (
        glClear, glClearColor, glMatrixMode, glLoadIdentity,
        glViewport, glEnable, glLightfv, glTranslatef,
        GL_COLOR_BUFFER_BIT, GL_DEPTH_BUFFER_BIT,
        GL_PROJECTION, GL_MODELVIEW, GL_POSITION,
    )
    from OpenGL.GLU import gluPerspective

    pygame.init()
    width, height = 900, 650
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Solar System — Sun Test Scene")

    glViewport(0, 0, width, height)
    glClearColor(0.015, 0.02, 0.06, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, width / height, 0.1, 100.0)

    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glLightfv(GL_LIGHT0, GL_POSITION, (5.0, 8.0, 10.0, 1.0))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.0, 1.0, 1.0, 1.0))
    glLightfv(GL_LIGHT0, GL_AMBIENT, (0.25, 0.25, 0.25, 1.0))

    clock = pygame.time.Clock()
    start_ticks = pygame.time.get_ticks()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        elapsed = (pygame.time.get_ticks() - start_ticks) / 1000.0

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        glTranslatef(0.0, 0.0, -9.0)

        draw_sun(elapsed)

        pygame.display.flip()
        clock.tick(60)

    global _quadric
    if _quadric is not None:
        gluDeleteQuadric(_quadric)
        _quadric = None
    pygame.quit()


if __name__ == "__main__":
    _run_test_scene()
