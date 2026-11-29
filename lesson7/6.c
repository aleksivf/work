#include <inttypes.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Shape shape_t;
typedef struct ShapeVTable vft_shape_t;

// Таблица виртуальных функций (vtable)
struct ShapeVTable {
    void (*draw)(const shape_t*);
    void (*move)(shape_t*, int, int);
};

// Базовый класс Shape
struct Shape {
    const vft_shape_t* vtable;
    int x, y;
};

// Полиморфные функции-обертки
void draw(const shape_t* c) {
    if (c && c->vtable && c->vtable->draw) {
        c->vtable->draw(c);
    }
}

void move(shape_t* c, int x, int y) {
    if (c && c->vtable && c->vtable->move) {
        c->vtable->move(c, x, y);
    }
}

// Общая функция перемещения по умолчанию
static void shape_move_default(shape_t* c, int x, int y) {
    c->x = x;
    c->y = y;
}

// Расчет расстояния от начала координат
double get_offset(const shape_t* c) {
    double a = c->x;
    double b = c->y;
    return sqrt((a * a) + (b * b));
}

// --- Реализация Circle ---
typedef struct Circle {
    shape_t base;
    int radius;
} circle_t;

static void circle_draw(const shape_t* shape) {
    const circle_t* circle = (const circle_t*)shape;
    printf("Circle at (%d, %d), R=%d\n", circle->base.x, circle->base.y, circle->radius);
}

static const vft_shape_t circle_vtable = {
    .draw = circle_draw,
    .move = shape_move_default
};

circle_t* circle_create(int x, int y, int radius) {
    circle_t* circle = malloc(sizeof(circle_t));
    if (!circle) return NULL;
    
    circle->base.vtable = &circle_vtable;
    circle->base.x = x;
    circle->base.y = y;
    circle->radius = radius;
    return circle;
}

// --- Реализация Rect ---
typedef struct Rect {
    shape_t base;
    int w, h;
} rect_t;

static void rect_draw(const shape_t* shape) {
    const rect_t* rect = (const rect_t*)shape;
    printf("Rect at (%d, %d), W=%d, H=%d\n", rect->base.x, rect->base.y, rect->w, rect->h);
}

static const vft_shape_t rect_vtable = {
    .draw = rect_draw,
    .move = shape_move_default
};

rect_t* rect_create(int x, int y, int w, int h) {
    rect_t* rect = malloc(sizeof(rect_t));
    if (!rect) return NULL;
    
    rect->base.vtable = &rect_vtable;
    rect->base.x = x;
    rect->base.y = y;
    rect->w = w;
    rect->h = h;
    return rect;
}

int main() {
    circle_t* c = circle_create(1, 1, 2);
    rect_t* r = rect_create(1, 1, 2, 3);

    // Демонстрация работы с Circle
    move((shape_t*)c, 2, 2);
    move((shape_t*)c, 2, 4);
    draw((const shape_t*)c);
    printf("Circle offset: %lf\n\n", get_offset((const shape_t*)c));

    // Демонстрация работы с Rect
    draw((const shape_t*)r);
    move((shape_t*)r, 5, 12);
    draw((const shape_t*)r);
    printf("Rect offset: %lf\n", get_offset((const shape_t*)r));

    // Освобождение памяти
    free(c);
    free(r);

    return 0;
}
