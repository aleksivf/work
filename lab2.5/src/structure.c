#include "structure.h"
#include "literals.h"
#include <complex.h>
#include <stdio.h>

void write_inf_to_scientists_array(Scientist scientists_array[], char name[], int hirsch_index, int index) {
    for (int i = 0; i < MAX_LETTERS_COUNT - 1; ++i) {
        if (name[i] == '\0') {
            scientists_array[index].name[i] = '\0';
            break;
        }
        scientists_array[index].name[i] = name[i];
    }
    scientists_array[index].hirsch_index = hirsch_index;
}

char* scientist_inf_to_string(Scientist scientist, char scientist_inf[]) {
  snprintf(scientist_inf, MAX_LETTERS_COUNT, "%s : %d",
             scientist.name, scientist.hirsch_index);
  return scientist_inf;
}