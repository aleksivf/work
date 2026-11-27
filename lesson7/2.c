#include <stdio.h>
#include <stdlib.h>

int main() {
    
    int* a = malloc(10 * sizeof(int));
    a[0] = 1;
    free(a);
    printf("%d", a[0]);

    return 0;

}