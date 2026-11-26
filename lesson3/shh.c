#include <limits.h>
#include <stdio.h>

int main() {
    int max_int = INT_MAX;
    if (max_int + 1 > max_int) {
        puts("NEVER");
    } else {
        puts("ALWAYS");
    }
}