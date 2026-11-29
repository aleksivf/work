typedef struct Shape shape_t;
typedef struct ShapeVTable vft_shape_t;
struct Shape VTable {
    void (*draw)(const shape_t*);
    void (*move)(shape_t*, int, int);
};
struct Shape {
    vft shape_t* vtable;
    int x, y;
};
void draw (const shape_t* c) {
    c->vtable->draw(c);
}

void move(shape_t* c, int x, int y) {
    c->vtable->move(c, x, y);
}

int main() {
    
}