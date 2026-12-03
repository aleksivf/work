#include "structure.h"
#include "literals.h"
#include <complex.h>
#include <string.h>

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
  int pos = 0;
  strncpy(scientist_inf, scientist.name, sizeof(*scientist_inf) - 3 - MAX_DIGITS_COUNT);
  scientist_inf[pos++] = ' ';
  scientist_inf[pos++] = ':';
  scientist_inf[pos++] = ' ';
  char temp[MAX_DIGITS_COUNT];
  int t = 0;
  int number = scientist.hirsch_index;
  while (number > 0) {
    temp[t++] = (number % NUMERAL_SYSTEM_BASE) +
                '0';
    number /= NUMERAL_SYSTEM_BASE;
  }
  while (t > 0) {
    scientist_inf[pos++] = temp[--t];
  }
  scientist_inf[pos] = '\0';
  return scientist_inf;
}