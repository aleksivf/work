#include "structure.h"
#include "literals.h"
#include <stdlib.h>

static int comparator(const void* a, const void* b) {
    return -(*(const int*)a - *(const int*)b);
}

void add_scientist_inf_to_array();

int calc_hirsch_index(int* citations_count_array, int works_count) {
    qsort(citations_count_array, works_count, sizeof(int), comparator);
    int hirsch_index = works_count;
    for (uchar i = 0; i < works_count; ++i) {
        if (citations_count_array[i] < i + 1) {
            hirsch_index = i;
            break;
        }
    }
    return hirsch_index;
}
