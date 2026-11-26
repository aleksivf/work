#include <stdio.h>
#include "calc/include/calc.h"

int main() {

    struct A* a = create_a();

    printf("%d\n", get_a(a));

    return 0;

}