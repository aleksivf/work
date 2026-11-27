#include <stdlib.h>
#include <stdio.h>

int main() {
    int i = 0;    

    while(1) {
        ++i;
        int* a = malloc(1024);
        printf("%d\n", i);
    }
}