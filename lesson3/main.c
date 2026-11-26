#include <limits.h>
#include <stdio.h>
#include <inttypes.h>

int popcount( unsigned char x ) {
    int count = 0;
    while(x) {
        x &= x-1;
        ++count;
    }
    return count;
}

 int max_(int a, int b) {
    return b + ((a - b) & ((a - b) >> (sizeof(int) * CHAR_BIT - 1)));
 }
 int min_(int a, int b) {
    return a - ((a - b) & ((a - b) >> (sizeof(int) * CHAR_BIT - 1)));
 }

int main() {

    unsigned char x = 0;    
    scanf("%d", (unsigned int*)&x);
    printf("%d", popcount(x));

}