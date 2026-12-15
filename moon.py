import math
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
_ring_quadric = None
def draw_moon(earth_x ,earth_y, earth_z, time_value):
    glPushMatrix()
    glTranslatef(earth_x,earth_y, earth_z)
    orbit_angle =time_value * 2
    local_x = 1.5 * math.cos(orbit_angle)
    local_z = 1.5 * math.sin(orbit_angle)
    glTranslatef(local_x, 0, local_z)
    glColor3f(0.8, 0.8, 0.85)  # Set moon color to gray
    glutSolidSphere(0.25,20,20)

    glPopMatrix()

def draw_saturn_rings(saturn_x ,saturn_y, saturn_z):
    global _ring_quadric
    if _ring_quadric is None:
        _ring_quadric = gluNewQuadric()

    glPushMatrix()
    glTranslatef(saturn_x, saturn_y, saturn_z)
    glRotatef(65, 1, 0, 0)  
    glRotatef(15,0,0,1)

    glColor3f(0.76,0.68,0.52)
    gluDisk( _ring_quadric, 1.35, 1.75, 48, 1)
    glColor3f(0.64,0.56,0.44)
    gluDisk( _ring_quadric, 1.82, 2.15, 48, 1)
    glPopMatrix()


    
if __name__ == "__main__":
    test_time = 0.0
    test_earth_position = [0.0, 0.0, 0.0]
    test_saturn_position = [3.5, 0.0, 0.0]
    def display():
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluLookAt(0 ,2, 7,0,0,0,0,1,0)
        glPushMatrix()
        glColor3f(0.2, 0.5, 1.0) 
        glutSolidSphere(0.7, 25, 25) 
        glPopMatrix()
        draw_moon(test_earth_position[0], test_earth_position[1], test_earth_position[2], test_time)  # Draw Moon relative to Earth

        glPushMatrix()
        glTranslatef(test_saturn_position[0], test_saturn_position[1], test_saturn_position[2])
        glColor3f(0.88, 0.75, 0.45) 
        glutSolidSphere(1.0, 30, 30)  
        glPopMatrix()
        draw_saturn_rings(test_saturn_position[0], test_saturn_position[1], test_saturn_position[2])

        
        glutSwapBuffers()
    def update(value):
        global test_time
        test_time += 0.03  # Increment time for moon's orbit
        glutPostRedisplay()  # Request a redraw
        glutTimerFunc(16, update, 0)  # Call update every 16 ms (~60 FPS)
    def reshape(w, h):
        glViewport(0, 0, w, h or 1) #??
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, w / float(h or 1), 0.1, 100) #??
        glMatrixMode(GL_MODELVIEW)
    def keyboard(key, x, y):
        step = 0.3
        if key == b'a':
            test_earth_position[0] -= step  # Move Earth left
        elif key == b'd':
            test_earth_position[0] += step  # Move Earth right
        elif key == b'w':
            test_earth_position[2] -= step  # Move Earth forward
        elif key == b's':
            test_earth_position[2] += step  # Move Earth backward   
            glutPostRedisplay()  # Request a redraw after moving Earth

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 600)
glutCreateWindow(b"Moon Simulation")
glEnable(GL_DEPTH_TEST) #??
glutDisplayFunc(display)
glutReshapeFunc(reshape)
glutKeyboardFunc(keyboard)
glutTimerFunc(16, update, 0)
glutMainLoop()