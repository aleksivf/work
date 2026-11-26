#include <stdio.h>
#include <limits.h>

int main() {

    long int f1 = 1, f2 = 1, f;
    int k;
    long int sum1 = 1, sum2 = 1;
    long int sum = 1,i = 1;
    scanf("%d", &k);

    puts("  1  1");

    while (1) {
        
        if (sum >= INT_MAX - f2) {
            puts("");
            printf("%3lld  %-3lld\n%3ld  %-3lld\n%3lld  %-3lld", i - 2, sum1, i - 1, sum2, i, sum);
            break;
        }

        i++;
        
        sum1 = 0 + sum2;
        sum2 = 0 + sum;

        sum += f2;
        f = f2;
        f2 += f1;
        f1 = f;

        if (i <= k ) printf("%3lld  %-3lld\n", i, sum); 

    }

}