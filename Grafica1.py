from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys
import math

# Ángulo de rotación
angulo = 0.0  

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)  # Fondo negro
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-10, 10, -10, 10)  # Ventana de coordenadas

def dibujar_cuadrado():
    # Dibuja un cuadrado centrado en el origen
    glBegin(GL_QUADS)
    glColor3f(0.0, 1.0, 0.0)  # Verde
    glVertex2f(-1.0, -1.0)
    glVertex2f(1.0, -1.0)
    glVertex2f(1.0, 1.0)
    glVertex2f(-1.0, 1.0)
    glEnd()

def display():
    global angulo
    glClear(GL_COLOR_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Punto fijo (ejemplo: (3, 2))
    px, py = 3.0, 2.0  

    # Transformaciones
    glTranslatef(px, py, 0.0)     # Traslada al punto fijo
    glRotatef(angulo, 0.0, 0.0, 1.0)  # Rota alrededor de Z
    glScalef(1.5, 1.5, 1.0)       # Escala
    glTranslatef(-px, -py, 0.0)   # Regresa para mantener el punto fijo

    # Dibuja el cuadrado
    dibujar_cuadrado()

    glutSwapBuffers()

def timer(value):
    global angulo
    angulo += 2  # Velocidad de rotación
    if angulo > 360:
        angulo -= 360
    glutPostRedisplay()
    glutTimerFunc(50, timer, 0)

def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(600, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Transformaciones en OpenGL")
    init()
    glutDisplayFunc(display)
    glutTimerFunc(50, timer, 0)
    glutMainLoop()

if __name__ == "__main__":
    main()
