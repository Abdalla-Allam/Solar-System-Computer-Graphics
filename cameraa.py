
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

import math


class Camera:

    def __init__(self):

       
        self.x = 0.0
        self.y = 15.0
        self.z = 35.0

        
        self.target_x = 0.0
        self.target_y = 0.0
        self.target_z = 0.0

 
        self.yaw = 0.0
        self.pitch = -20.0

       
        self.move_speed = 1.0

        self.zoom_speed = 2.0
        self.min_zoom = 5.0
        self.max_zoom = 100.0

     
        self.fov = 45.0
        self.near_plane = 0.1
        self.far_plane = 500.0


   
    # INITIAL CAMERA POSITION
    

    def reset(self):

        self.x = 0.0
        self.y = 15.0
        self.z = 35.0

        self.target_x = 0.0
        self.target_y = 0.0
        self.target_z = 0.0

        self.yaw = 0.0
        self.pitch = -20.0


    # 3D PERSPECTIVE
    

    def set_perspective(self, width, height):

        if height == 0:
            height = 1

        aspect = width / float(height)

        glViewport(0, 0, width, height)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        gluPerspective(
            self.fov,
            aspect,
            self.near_plane,
            self.far_plane
        )

        glMatrixMode(GL_MODELVIEW)


   
    # CAMERA VIEW
   

    def apply(self):

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

       
        yaw_rad = math.radians(self.yaw)
        pitch_rad = math.radians(self.pitch)

        direction_x = math.sin(yaw_rad) * math.cos(pitch_rad)
        direction_y = math.sin(pitch_rad)
        direction_z = -math.cos(yaw_rad) * math.cos(pitch_rad)

        
        look_x = self.x + direction_x
        look_y = self.y + direction_y
        look_z = self.z + direction_z

        gluLookAt(
            self.x, self.y, self.z,
            look_x, look_y, look_z,
            0.0, 1.0, 0.0
        )


  
    # ZOOM IN / ZOOM OUT
  

    def zoom_in(self):

        self.z -= self.zoom_speed

        if self.z < self.min_zoom:
            self.z = self.min_zoom


    def zoom_out(self):

        self.z += self.zoom_speed

        if self.z > self.max_zoom:
            self.z = self.max_zoom

    
   

    def move_left(self):
        self.x -= self.move_speed


    def move_right(self):
        self.x += self.move_speed


    def move_up(self):
        self.y += self.move_speed


    def move_down(self):
        self.y -= self.move_speed


    def move_forward(self):

        yaw_rad = math.radians(self.yaw)

        self.x += math.sin(yaw_rad) * self.move_speed
        self.z -= math.cos(yaw_rad) * self.move_speed


    def move_backward(self):

        yaw_rad = math.radians(self.yaw)

        self.x -= math.sin(yaw_rad) * self.move_speed
        self.z += math.cos(yaw_rad) * self.move_speed


  

    def rotate_left(self):
        self.yaw -= 5.0


    def rotate_right(self):
        self.yaw += 5.0


    def rotate_up(self):

        self.pitch += 5.0

        if self.pitch > 89.0:
            self.pitch = 89.0


    def rotate_down(self):

        self.pitch -= 5.0

        if self.pitch < -89.0:
            self.pitch = -89.0






camera = Camera()



# KEYBOARD CALLBACK


def keyboard(key, x, y):

    key = key.decode("utf-8").lower()

    
    if key == 'w':
        camera.move_forward()

    elif key == 's':
        camera.move_backward()

    elif key == 'a':
        camera.move_left()

    elif key == 'd':
        camera.move_right()

    elif key == 'q':
        camera.move_up()

    elif key == 'e':
        camera.move_down()

    # Zoom
    elif key == '+':
        camera.zoom_in()

    elif key == '-':
        camera.zoom_out()

    # Reset camera
    elif key == 'r':
        camera.reset()

    glutPostRedisplay()



# SPECIAL KEYBOARD CALLBACK


def special_keyboard(key, x, y):

    # Camera rotation
    if key == GLUT_KEY_LEFT:
        camera.rotate_left()

    elif key == GLUT_KEY_RIGHT:
        camera.rotate_right()

    elif key == GLUT_KEY_UP:
        camera.rotate_up()

    elif key == GLUT_KEY_DOWN:
        camera.rotate_down()

    glutPostRedisplay()



# WINDOW RESIZE CALLBACK


def reshape(width, height):

    camera.set_perspective(width, height)



# REGISTER CAMERA CONTROLS


def register_camera_controls():

    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keyboard)
    glutReshapeFunc(reshape)
