#include <stdio.h>

void f(int *p) {
    printf("%d", *p);
}

int main() {
    
    int a = 10;
    f(&a);

}