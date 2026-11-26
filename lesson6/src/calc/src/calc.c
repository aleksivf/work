#include <stdlib.h>
struct A {
    int a;
};

struct A* create_a() {
    struct A* a = (struct A*) malloc(sizeof(struct A));
    a->a = 1;
    return a;
}

int get_a(struct A* a) {
    return a->a;
}