#include <stdio.h>

int main() {

    int d=67, e=67;
    char f[2];
    int a = scanf("%d", &d);
    int b = scanf("%d", &e);
    int c = scanf("%s", f);

    printf("1 %d %d      2 %d %d      3 %d %s\n", a, d, b, e, c, f);
}