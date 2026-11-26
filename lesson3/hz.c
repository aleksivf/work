#include <stdio.h>
#include<stdint.h>

#define SHITF_AMOUNT 16
#define SHIFT_MASK ((1 << SHITF_AMOUNT) -1)
#define SHIT_FMT "%d."


#define SFMT "%d.%d"
#define SI(x) ((x) >> SHITF_AMOUNT)
#define SF(x, s) (((x) & SHIFT_MASK) * (s) \
     / (1 << SHITF_AMOUNT))

int main() {

    int32_t x = 120 << SHITF_AMOUNT;
    int32_t sum = x + 10 << SHITF_AMOUNT;
    int32_t mul = x * 3;
    int32_t div = x / 7;


    printf("div = " SFMT "\n", SI(div), SF(div, 1l));
    printf("div = " SFMT "\n", SI(div), SF(div, 10l));
    printf("div = " SFMT "\n", SI(div), SF(div, 100l));
    printf("div = " SFMT "\n", SI(div), SF(div, 1000l));

}