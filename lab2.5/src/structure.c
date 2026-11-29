#include "structure.h"
#include "literals.h"
#include <stdio.h>

void print_inf(char scientists_array[][MAX_LETTERS_COUNT], int dataset_count)
{
    for (uchar i = 0; i < dataset_count;
       printf(OUTPUT_FORMAT, scientists_array[i]),
             ++i)
    ;
}

void add_scientist_inf_to_scientists_array(
    char name[], int hirsch_index, char scientists_array[][MAX_LETTERS_COUNT], int scientist_number) {
  int pos = 0;
  for (int j = 0; name[j] != '\0'; ++j) {
    scientists_array[scientist_number][pos++] = name[j];
  }
  scientists_array[scientist_number][pos++] = ' ';
  scientists_array[scientist_number][pos++] = ':';
  scientists_array[scientist_number][pos++] = ' ';
  char temp[MAX_DIGITS_COUNT];
  int t = 0;
  int number = hirsch_index;
  while (number > 0) {
    temp[t++] = (number % NUMERAL_SYSTEM_BASE) +
                '0';
    number /= NUMERAL_SYSTEM_BASE;
  }
  while (t > 0) {
    scientists_array[scientist_number][pos++] = temp[--t];
  }
  scientists_array[scientist_number][pos] = '\0';
}