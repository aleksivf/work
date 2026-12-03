#include <inttypes.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Shape {
    int x, y;
}   shape_t;

void move(shape_t* c, int x, int y)
{
    c->x = x;
    c->y = y;
}

typedef  struct Circle {
    shape_t base;
    int radius;
} circle_t;

typedef struct Rect {
    shape_t base;
    int w, h;
} rect_t;

rect_t* rect_create(int x, int y, int w, int h) {
    rect_t* rect = malloc(sizeof(rect_t));
    rect->base.x = x; rect->base.y = y;
    rect->w = w; rect->h = h;
    return rect;
}

circle_t* circle_create(int x, int y, int radius) {
    circle_t* circle = malloc(sizeof(circle_t));
    circle->base.x = x; circle->base.y = y;
    circle->radius = radius;
    return circle;
}

double get_offset(shape_t* c) {
    int a = c->x;
    int b = c->y;
    return sqrt((a*a)+(b*b));
}

int main() {

    circle_t* c = circle_create(1, 1, 2);
    rect_t* r = rect_create(1, 1, 2, 3);

    move ((shape_t*)c, 2, 2);
    move ((shape_t*)c, 2, 4);

    printf("%lf", get_offset((shape_t*)c));
}