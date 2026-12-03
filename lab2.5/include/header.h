#include "literals.h"
#include "structure.h"

int comparator(const void *a, const void *b);

void clear_buffer();

void clear_character();

int calc_hirsch_index(int *citations_count_array, int works_count);

char* scientist_inf_to_string(Scientist scientist, char scientist_inf[]);

void write_inf_to_scientists_array(Scientist scientists_array[], char name[], int hirsch_index, int index);