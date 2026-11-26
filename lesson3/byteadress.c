#include <stdio.h>

int main () {
    unsigned long long v = 0xAEEE1234;
    unsigned char* p;
    for (p = (void*)(&v + 1) - 1; (unsigned char*)p != (unsigned char*)(&v); --p) {
        printf("%#.2x ", *p);
    }
}