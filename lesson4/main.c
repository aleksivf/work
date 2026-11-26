#include <stdint.h>
#include <stdio.h>
#include <time.h>
#include <stddef.h>

typedef struct {

    time_t time;
    int low;
    int high;
    int err;

} Measurment;

int main() {

    int number = 1;
    // if (scanf("%d", number) != 1) {
    //     fputs("Неверно введено количество структур в массиве", stderr);
    //     return 1;
    // }
    
    printf("%d\n", offsetof(Measurment, time));
    printf("%d\n", offsetof(Measurment, low));
    printf("%d\n", offsetof(Measurment, high));
    printf("%d\n", offsetof(Measurment, err));

    Measurment array[number];
    for (char *p = (char*)array; (void*)p != (void*)(array + number); ++p) {
        size_t idx = ((char*)p - (char*)array) / sizeof(Measurment);
        size_t inner_position  =((char*)p - (char*)array) % sizeof(Measurment);

    }

}