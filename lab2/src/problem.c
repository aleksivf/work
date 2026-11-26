#include "structure.h"
#include "literals.h"
#include <stdio.h>


extern void qsort(void *__base, size_t __nmemb, size_t __size,
		   __compar_fn_t __compar) __nonnull ((1, 4));

static int comparator(const void* a, const void* b) {
    return -(*(const int*)a - *(const int*)b);
}

void clear_buffer() {
    int character;
    while ((character = getchar()) != '\n' && character != EOF);
}

void clear_character() {
    int character;
    while ((character = getchar()) != ' ' && character != '\n' && character != eof);
}

int calc_hirsch_index(int* citations_count_array, int works_count) {
    qsort(citations_count_array, works_count, sizeof(int), comparator);
    int hirsch_index = works_count;
    for (unsigned char i = 0; i < works_count; ++i) {
        if (citations_count_array[i] < i + 1) {
            hirsch_index = i;
            break;
        }
    }
    return hirsch_index;
}
