#include "structure.h"
#include "literals.h"
#include <stdio.h>

void get_inf(Scientist scientists_array[], char name[], int hirsch_index, int counter) {
    for (int i = 0; i < MAX_LETTERS_COUNT - 1; ++i) {
        if (name[i] == '\0') {
            scientists_array[counter].name[i] = '\0';
            break;
        }
        scientists_array[counter].name[i] = name[i];
    }
    scientists_array[counter].hirsch_index = hirsch_index;
}

void convert_scientists_array_to_strings_array(Scientist scientists_array[], char strings_array[][MAX_LETTERS_COUNT], int dataset_count) {
    for (uchar i = 0; i < dataset_count; ++i) {
        int pos = 0;
        for (int j = 0; scientists_array[i].name[j] != '\0'; ++j) {
            strings_array[i][pos++] = scientists_array[i].name[j];
        }
        strings_array[i][pos++] = ' ';
        strings_array[i][pos++] = ':';
        strings_array[i][pos++] = ' ';
        char temp[MAX_DIGITS_COUNT];
        int t = 0;
        int number = scientists_array[i].hirsch_index;
        while (number > 0) {
            temp[t++] = (number % NUMERAL_SYSTEM_BASE) + '0'; // Берем последнюю цифру и делаем из нее char
            number /= NUMERAL_SYSTEM_BASE;
        }
        while (t > 0) {
            strings_array[i][pos++] = temp[--t];
        }
        strings_array[i][pos] = '\0';
    }
}

void print_inf(Scientist scientists_array[], int dataset_count) {
    for (uchar i = 0; i < dataset_count;
       printf(OUTPUT_FORMAT, scientists_array[i].name,
              scientists_array[i].hirsch_index),
             ++i)
    ;
}