from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# =====================================================
# Global Variables
# =====================================================

car1_y = 1.0
car2_x = -1.0

signal_green_vertical = False
signal_green_horizontal = True

signal_timer = 0


# =====================================================
# Draw Road
# =====================================================

def draw_road():

    # কী করছে:
    # vertical এবং horizontal road তৈরি করছে

    # কখন লাগছে:
    # intersection road simulation এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # traffic junction এবং city road এ

    glColor3f(0.2, 0.2, 0.2)

    # Vertical Road
    glBegin(GL_POLYGON)

    glVertex2f(-0.2, -1)
    glVertex2f(0.2, -1)
    glVertex2f(0.2, 1)
    glVertex2f(-0.2, 1)

    glEnd()

    # Horizontal Road
    glBegin(GL_POLYGON)

    glVertex2f(-1, -0.3)
    glVertex2f(1, -0.3)
    glVertex2f(1, 0.3)
    glVertex2f(-1, 0.3)

    glEnd()


# =====================================================
# Draw Road Lines
# =====================================================

def draw_road_lines():

    # কী করছে:
    # রাস্তার মাঝখানের সাদা লাইন draw করছে

    # কখন লাগছে:
    # lane marking করার সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # highway এবং city road এ

    glColor3f(1, 1, 1)

    glLineWidth(4)

    # Vertical Dashed Line
    y = -1

    while y < 1:

        glBegin(GL_LINES)

        glVertex2f(0, y)
        glVertex2f(0, y + 0.12)

        glEnd()

        y += 0.25

    # Horizontal Dashed Line
    x = -1

    while x < 1:

        glBegin(GL_LINES)

        glVertex2f(x, 0)
        glVertex2f(x + 0.08, 0)

        glEnd()

        x += 0.16


# =====================================================
# Draw Vertical Car
# =====================================================

def draw_vertical_car():

    global car1_y

    # কী করছে:
    # উপর থেকে নিচে গাড়ি draw করছে

    # কখন লাগছে:
    # traffic movement simulation এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # traffic control system এ

    glColor3f(1, 0, 0)

    glBegin(GL_POLYGON)

    glVertex2f(-0.1, car1_y)
    glVertex2f(0.06, car1_y)
    glVertex2f(0.06, car1_y - 0.12)
    glVertex2f(-0.1, car1_y - 0.12)

    glEnd()

    # Wheels
    glColor3f(0, 0, 0)

    glPointSize(10)

    glBegin(GL_POINTS)

    glVertex2f(-0.07, car1_y - 0.12)
    glVertex2f(0.03, car1_y - 0.12)

    glEnd()


# =====================================================
# Draw Horizontal Car
# =====================================================

def draw_horizontal_car():

    global car2_x

    # কী করছে:
    # বাম থেকে ডানে গাড়ি draw করছে

    # কখন লাগছে:
    # vehicle animation এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # traffic simulator এবং driving game এ

    glColor3f(0, 0, 1)

    glBegin(GL_POLYGON)

    glVertex2f(car2_x, -0.15)
    glVertex2f(car2_x + 0.16, -0.15)
    glVertex2f(car2_x + 0.16, -0.05)
    glVertex2f(car2_x, -0.05)

    glEnd()

    # Wheels

    glColor3f(0, 0, 0)

    glPointSize(10)

    glBegin(GL_POINTS)

    glVertex2f(car2_x + 0.03, -0.16)
    glVertex2f(car2_x + 0.13, -0.16)

    glEnd()


# =====================================================
# Draw Signal Box
# =====================================================

def draw_signal_box():

    # কী করছে:
    # traffic signal box তৈরি করছে

    # কখন লাগছে:
    # signal system draw করার সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # রাস্তার signal light এ

    glColor3f(0.1, 0.1, 0.1)

    glBegin(GL_POLYGON)

    glVertex2f(0.3, 0.45)
    glVertex2f(0.42, 0.45)
    glVertex2f(0.42, 0.75)
    glVertex2f(0.3, 0.75)

    glEnd()


# =====================================================
# Draw Traffic Lights
# =====================================================

def draw_signal_lights():

    global signal_green_vertical

    # RED LIGHT

    if signal_green_vertical:
        glColor3f(0.3, 0, 0)

    else:
        glColor3f(1, 0, 0)

    glPointSize(25)

    glBegin(GL_POINTS)

    glVertex2f(0.36, 0.65)

    glEnd()

    # GREEN LIGHT

    if signal_green_vertical:
        glColor3f(0, 1, 0)

    else:
        glColor3f(0, 0.3, 0)

    glBegin(GL_POINTS)

    glVertex2f(0.36, 0.53)

    glEnd()


# =====================================================
# Draw Collision Warning
# =====================================================

def draw_warning():

    # কী করছে:
    # accident warning line draw করছে

    # কখন লাগছে:
    # দুই গাড়ি কাছাকাছি আসলে

    # real world-এ এটা কোথায় দেখা যায়:
    # smart traffic monitoring system এ

    if -0.05 < car2_x < 0.1 and 0.15 < car1_y < 0.35:

        glColor3f(1, 1, 0)

        glLineWidth(6)

        glBegin(GL_LINES)

        glVertex2f(-0.08, 0.08)
        glVertex2f(0.08, -0.08)

        glEnd()


# =====================================================
# Display Function
# =====================================================

def display():

    # কী করছে:
    # সব graphics screen এ দেখাচ্ছে

    # কখন লাগছে:
    # rendering এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # graphics engine এবং game rendering এ

    glClear(GL_COLOR_BUFFER_BIT)

    draw_road()
    draw_road_lines()

    draw_vertical_car()
    draw_horizontal_car()

    draw_signal_box()
    draw_signal_lights()

    draw_warning()

    glutSwapBuffers()


# =====================================================
# Update Function
# =====================================================

def update(value):

    global car1_y
    global car2_x

    global signal_green_vertical
    global signal_green_horizontal

    global signal_timer

    # কী করছে:
    # গাড়িগুলোকে move করাচ্ছে

    # কখন লাগছে:
    # animation এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # vehicle simulation এবং smart traffic system এ

    # Automatic Signal Change
    signal_timer += 1

    if signal_timer > 300:

        signal_timer = 0

        signal_green_vertical = not signal_green_vertical
        signal_green_horizontal = not signal_green_horizontal

    # Vertical Car Logic

    if car1_y > 0.25:

        car1_y -= 0.01

    else:

        if signal_green_vertical:
            car1_y -= 0.01

    # Horizontal Car Logic

    if car2_x < -0.1:

        car2_x += 0.01

    else:

        if signal_green_horizontal:
            car2_x += 0.01

    # Reset Cars

    if car1_y < -1:

        car1_y = 1

    if car2_x > 1:

        car2_x = -1

    glutPostRedisplay()

    glutTimerFunc(16, update, 0)


# =====================================================
# Keyboard Function
# =====================================================

def keyboard(key, x, y):

    global signal_green_vertical
    global signal_green_horizontal

    # কী করছে:
    # keyboard দিয়ে signal control করছে

    # কখন লাগছে:
    # user interaction এর সময়

    # real world-এ এটা কোথায় দেখা যায়:
    # smart traffic management system এ

    # v চাপলে vertical road green হবে
    if key == b'v':

        signal_green_vertical = True
        signal_green_horizontal = False

    # h চাপলে horizontal road green হবে
    if key == b'h':

        signal_green_vertical = False
        signal_green_horizontal = True


# =====================================================
# Main Function
# =====================================================

glutInit()

glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)

glutInitWindowSize(1000, 900)

glutInitWindowPosition(100, 50)

glutCreateWindow(b"Smart Traffic Signal Simulation")

glutDisplayFunc(display)

glutKeyboardFunc(keyboard)

glutTimerFunc(16, update, 0)

# Sky Blue Background
glClearColor(0.55, 0.8, 0.95, 1)

glutMainLoop()