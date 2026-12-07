from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
lighting_enabled = True

def setup_lighting(lighting_enabled=True):
    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)
    glEnable(GL_NORMALIZE)

    if lighting_enabled:
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glLightfv(GL_LIGHT0, GL_AMBIENT, [0.15, 0.15, 0.15, 1.0])
        glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 0.98, 0.9, 1.0])
        glLightfv(GL_LIGHT0, GL_SPECULAR, [0.25, 0.25, 0.25, 1.0])

    elif lighting_enabled==False:
        glDisable(GL_LIGHTING)

def update_light_position():
        glLightfv(GL_LIGHT0, GL_POSITION, [0.0, 0.0, 0.0, 1.0])

def apply_planet_material(colour):
    r, g, b = colour
    glMaterialfv(GL_FRONT, GL_DIFFUSE,  [r, g, b, 1.0])
    glMaterialfv(GL_FRONT, GL_AMBIENT,  [r * 0.2, g * 0.2, b * 0.2, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.15, 0.15, 0.15, 1.0])
    glMaterialf(GL_FRONT, GL_SHININESS, 12.0)
    glMaterialfv(GL_FRONT, GL_EMISSION, [0.0, 0.0, 0.0, 1.0])


def apply_sun_material(colour):
    r, g, b = colour
    glMaterialfv(GL_FRONT, GL_DIFFUSE,  [0.0, 0.0, 0.0, 1.0])
    glMaterialfv(GL_FRONT, GL_AMBIENT,  [0.0, 0.0, 0.0, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.15, 0.15, 0.15, 1.0])
    glMaterialf(GL_FRONT, GL_SHININESS, 12.0)
    glMaterialfv(GL_FRONT, GL_EMISSION, [r, g, b, 1.0])


#test code to verify lighting module functionality

if __name__ == "__main__":
    import sys

    current_view = 1
    lighting_on = True

    # (position, radius, (r, g, b)) in the X-Z plane
    test_planets = [
        ((2.8, 0.0, 0.0),  0.45, (0.2, 0.5, 1.0)),   # Blue planet
        ((-4.2, 0.0, 1.5), 0.35, (0.85, 0.3, 0.2)),  # Red planet
        ((1.2, 0.0, -5.5), 0.65, (0.9, 0.75, 0.45)), # Gas giant
    ]

    def display():
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        # Camera presets to verify shading from multiple angles
        if current_view == 1:
            gluLookAt(0.0, 5.0, 10.0,  0.0, 0.0, 0.0,  0.0, 1.0, 0.0)  # Angled view
        elif current_view == 2:
            gluLookAt(0.0, 0.6, 11.0,  0.0, 0.0, 0.0,  0.0, 1.0, 0.0)  # Side / eye-level
        elif current_view == 3:
            gluLookAt(0.0, 13.0, 0.1,  0.0, 0.0, 0.0,  0.0, 1.0, 0.0)  # Top-down

        # Lock point light to the Sun at (0, 0, 0) after setting camera
        update_light_position()

        # Draw Sun at origin
        glPushMatrix()
        apply_sun_material((1.0, 0.85, 0.2))
        glutSolidSphere(1.0, 32, 32)
        glPopMatrix()

        # Draw test planets
        for (x, y, z), radius, colour in test_planets:
            glPushMatrix()
            glTranslatef(x, y, z)
            apply_planet_material(colour)
            glutSolidSphere(radius, 32, 32)
            glPopMatrix()

        glutSwapBuffers()

    def reshape(width, height):
        if height == 0:
            height = 1
        glViewport(0, 0, width, height)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, width / float(height), 0.1, 100.0)
        glMatrixMode(GL_MODELVIEW)

    def keyboard(key, x, y):
        global current_view, lighting_on
        if key == b'1':
            current_view = 1
        elif key == b'2':
            current_view = 2
        elif key == b'3':
            current_view = 3
        elif key in (b'l', b'L'):
            lighting_on = not lighting_on
            setup_lighting(lighting_on)
        elif key == b'\x1b':  # ESC to close
            sys.exit(0)
        glutPostRedisplay()

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Lighting Module Test")

    glClearColor(0.02, 0.02, 0.05, 1.0)
    setup_lighting(True)

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutMainLoop()