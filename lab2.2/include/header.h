#include "literals.h"
#include "structure.h"
#include <stdio.h>

int comparator(const void *a, const void *b);

void clear_buffer();

void clear_character();

int calc_hirsch_index(int *citations_count_array, int works_count);

static void qsort(void *__base, size_t __nmemb, size_t __size,
                  __compar_fn_t __compar) __nonnull((1, 4));
