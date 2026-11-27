#include <stddef.h>
#include <stdio.h>

int main() {
    
    int size = 8;
    size_t offset = 16;
    size_t size_aligned = (size + (offset - 1) & ~(offset - 1));
    
    void *original_rsp;
    void *ptr;

    asm volatile (
        "movq %%rsp, %0"
        : "=r" (original_rsp)
    );

    asm volatile (
        "subq %1, %%rsp\n"
        "movq %%rsp, %0"
        : "=r" (ptr)
        : "r" (size_aligned)
        : "memory"
    );

    char *array = (char*)ptr;
    for (size_t i = 0; i < size; ++i) {
        array[i] = i;
    }

    asm volatile (
        "movq %0, %%rsp"
        :
        : "r" (original_rsp)
        : "memory"
    );



    printf("%d\n", array[3]);
}