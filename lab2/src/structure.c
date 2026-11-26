#include "structure.h"
#include "literals.h"
#include <stdio.h>

void get_inf(Scientist scientists_array[], char name[], int hirsch_index, int counter) {
    for (int i = 0; i < 49; ++i) {
        if (name[i] == '\0') {
            scientists_array[counter].name[i] = '\0';
            break;
        }
        scientists_array[counter].name[i] = name[i];
    }
    scientists_array[counter].hirsch_index = hirsch_index;
}

void print_inf(Scientist scientists_array[], int dataset_count) {
    for (uchar i = 0; i < dataset_count;
       printf(OUTPUT_FORMAT, scientists_array[i].name,
              scientists_array[i].hirsch_index),
             ++i)
    ;
}