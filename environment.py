
import math
import random

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

DEFAULT_ORBIT_RADII = [4.0, 6.0, 8.5, 11.0, 15.0, 19.0, 23.0, 27.0]

SUN_POSITION = (0.0, 0.0, 0.0)   

STAR_COUNT = 500                  
STAR_MIN_DISTANCE = 60.0          
STAR_MAX_DISTANCE = 95.0          
STAR_CONE_HALF_ANGLE = 60.0       
STAR_SEED = 42                   
ORBIT_SEGMENTS = 128              
ORBIT_COLOR = (0.30, 0.35, 0.45)  
ORBIT_LINE_WIDTH = 1.0            
BACKGROUND_COLOR = (0.0, 0.0, 0.03, 1.0)   
_orbit_radii = list(DEFAULT_ORBIT_RADII)
_stars_small = []   
_stars_large = []   
_is_setup = False

def get_orbit_radii():
    
    return list(_orbit_radii)


def _generate_stars(count, min_dist, max_dist, cone_deg, seed):
    rng = random.Random(seed)
    cos_max = math.cos(math.radians(cone_deg))
    small, large = [], []
    for _ in range(count):
        cos_t = rng.uniform(cos_max, 1.0)
        sin_t = math.sqrt(1.0 - cos_t * cos_t)
        phi = rng.uniform(0.0, 2.0 * math.pi)
        dist = rng.uniform(min_dist, max_dist)

        x = dist * sin_t * math.cos(phi)
        y = dist * sin_t * math.sin(phi)
        z = -dist * cos_t

        brightness = rng.uniform(0.4, 1.0)      
        if rng.random() < 0.15:                 
            large.append((x, y, z, brightness))
        else:
            small.append((x, y, z, brightness))
    return small, large


def setup_environment(orbit_radii=None,
                      star_count=STAR_COUNT,
                      star_seed=STAR_SEED,
                      background_color=BACKGROUND_COLOR):
    
    global _orbit_radii, _stars_small, _stars_large, _is_setup

    glClearColor(*background_color)     
    glEnable(GL_DEPTH_TEST)             

    if orbit_radii is not None:
        _orbit_radii = list(orbit_radii)
    else:
        _orbit_radii = list(DEFAULT_ORBIT_RADII)

    
    _stars_small, _stars_large = _generate_stars(
        star_count, STAR_MIN_DISTANCE, STAR_MAX_DISTANCE,
        STAR_CONE_HALF_ANGLE, star_seed)

    _is_setup = True


def _draw_stars():

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()                    

    glDepthMask(GL_FALSE)               

    
    for size, batch in ((1.0, _stars_small), (2.0, _stars_large)):
        glPointSize(size)
        glBegin(GL_POINTS)
        for (x, y, z, b) in batch:
            glColor3f(b, b, b)          
            glVertex3f(x, y, z)
        glEnd()

    glPopMatrix()                       


def _draw_orbits():
    
    cx, cy, cz = SUN_POSITION
    glLineWidth(ORBIT_LINE_WIDTH)
    glColor3f(*ORBIT_COLOR)

    for radius in _orbit_radii:
        glBegin(GL_LINE_LOOP)           
        for i in range(ORBIT_SEGMENTS):
            theta = 2.0 * math.pi * i / ORBIT_SEGMENTS
            
            glVertex3f(cx + radius * math.cos(theta),
                       cy,
                       cz + radius * math.sin(theta))
        glEnd()


def draw_environment(show_orbits=True, show_stars=True):
   
    if not _is_setup:
        setup_environment()             

    
    glPushAttrib(GL_ENABLE_BIT | GL_CURRENT_BIT | GL_LINE_BIT |
                 GL_POINT_BIT | GL_DEPTH_BUFFER_BIT | GL_TRANSFORM_BIT)

    glDisable(GL_LIGHTING)              
    glDisable(GL_TEXTURE_2D)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()

    if show_stars:
        _draw_stars()                   
    if show_orbits:
        _draw_orbits()

    glPopMatrix()
    glPopAttrib()


if __name__ == "__main__":
    import sys

    # Test-only state
    show_stars_flag = True
    show_orbits_flag = True

    DEFAULT_TILT = 25.0        
    DEFAULT_SPIN = 0.0         
    DEFAULT_DISTANCE = 55.0    

    tilt = DEFAULT_TILT
    spin = DEFAULT_SPIN
    cam_distance = DEFAULT_DISTANCE

    dragging = False
    last_x = last_y = 0
    win_w, win_h = 900, 700

    def reshape(w, h):

        win_w, win_h = w, max(h, 1)
        glViewport(0, 0, win_w, win_h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        
        gluPerspective(45.0, win_w / float(win_h), 0.1, 300.0)
        glMatrixMode(GL_MODELVIEW)

    def display():
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        gluLookAt(0.0, 0.0, cam_distance,   
                  0.0, 0.0, 0.0,            
                  0.0, 1.0, 0.0)            

        
        glRotatef(tilt, 1.0, 0.0, 0.0)      
        glRotatef(spin, 0.0, 1.0, 0.0)      

        draw_environment(show_orbits=show_orbits_flag, show_stars=show_stars_flag)

        glPushMatrix()
        glPointSize(8.0)
        glColor3f(1.0, 0.85, 0.2)
        glBegin(GL_POINTS)
        glVertex3f(0.0, 0.0, 0.0)
        glEnd()
        glPopMatrix()

        glutSwapBuffers()   

    def mouse(button, state, x, y):
        
        global dragging, last_x, last_y, cam_distance
        if button == GLUT_LEFT_BUTTON:
            dragging = (state == GLUT_DOWN)
            last_x, last_y = x, y
        elif state == GLUT_DOWN and button == 3:      
            cam_distance = max(25.0, cam_distance - 3.0)
            glutPostRedisplay()
        elif state == GLUT_DOWN and button == 4:      
            cam_distance = min(110.0, cam_distance + 3.0)
            glutPostRedisplay()

    def motion(x, y):
        
        global spin, tilt, last_x, last_y
        if not dragging:
            return
        spin += (x - last_x) * 0.4                    
        tilt += (y - last_y) * 0.4                    
        tilt = max(-90.0, min(90.0, tilt))            
        last_x, last_y = x, y
        glutPostRedisplay()

    def menu(item):
        
        global show_stars_flag, show_orbits_flag, tilt, spin, cam_distance
        if item == 1:
            show_stars_flag = not show_stars_flag
        elif item == 2:
            show_orbits_flag = not show_orbits_flag
        elif item == 3:
            tilt, spin, cam_distance = DEFAULT_TILT, DEFAULT_SPIN, DEFAULT_DISTANCE
        elif item == 4:
            sys.exit(0)
        glutPostRedisplay()
        return 0

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(win_w, win_h)
    glutCreateWindow(b"environment.py - standalone test (mouse only)")

    setup_environment()             
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutMouseFunc(mouse)            
    glutMotionFunc(motion)

    glutCreateMenu(menu)
    glutAddMenuEntry(b"Toggle stars", 1)
    glutAddMenuEntry(b"Toggle orbits", 2)
    glutAddMenuEntry(b"Reset view", 3)
    glutAddMenuEntry(b"Quit", 4)
    glutAttachMenu(GLUT_RIGHT_BUTTON)

    print("Left-drag = rotate/tilt orbits | wheel = zoom | right-click = menu")
    glutMainLoop()