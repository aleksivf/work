#include <stdio.h>
#include <stdlib.h>

struct Shape;

typedef void (*draw_func_t)(const struct Shape*);

// typedef struct Shape {
//     int x, y;
//     draw_func_t draw;//abs func
// } shape_t;


// void draw (const shape_t* c) {
//     c->draw(c);
// }

// void move(shape_t* c, int x, int y)
// {
//     c->x = x;
//     c->y = y;
// }


struct Shape {
    vft_shape_t* vtable;
    int x, y;
};
typedef  struct Circle {
    shape_t base;
    int radius;
} circle_t;
void draw (const shape_t* c) {
    c->vtable->draw(c);
}

void move(shape_t* c, int x, int y) {
    c->vtable->move(c, x, y);
}
circle_t* circle_create(int x, int y, int radius) {
    circle_t* circle = malloc(sizeof(circle_t));
    circle->base.x = x; circle->base.y = y;
    circle->radius = radius;
    return circle;
}

static void circle_draw(const shape_t* shape) {
    const circle_t* circle = (const circle_t*)shape;
    printf("Circle at (%d, %d), R=%d\n", circle->base.x, circle->base.y, circle->radius);
}

typedef struct Shape shape_t;
typedef struct ShapeVTable vft_shape_t;
struct Shape VTable {
    void (*draw)(const shape_t*);
    void (*move)(shape_t*, int, int);
};

int main() {

    const circle_t* c = circle_create(1, 1, 2);
    // const rect_t* r = rect_create(1, 1, 2, 3);

    move ((shape_t*)c, 2, 2);
    // move ((shape_t*)c, 2, 4);

    draw((const shape_t*)c);


}