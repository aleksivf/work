#include "header.h"
#include "literals.h"
#include "logging.h"
#include <stdio.h>

int main() {

  int dataset_count;
  if (scanf(DATASET_COUNT_INPUT_FORMAT, &dataset_count) !=
          CORRECT_COUNT_OF_DATASET_COUNT ||
      dataset_count > DATASET_COUNT_MAX || dataset_count < DATASET_COUNT_MIN) {
    LWARN(STDERR_OUTPUT_ERROR_DATASET_COUNT_INPUT)
    fputs(ERROR_DATASET_COUNT_INPUT, stdout);
    return 1;
  } else {
    _LOGF("DBG", DEBUG_DATASET_COUNT_INPUT_OUTPUT, dataset_count);
  }

  Scientist scientists_array[dataset_count];
  
  for (uchar i = 0; i < dataset_count; ++i) {
    
    char name[MAX_LETTERS_COUNT];
    int works_count;

    if (scanf(DATA_INPUT_FORMAT, name, &works_count) !=
            CORRECT_SCIENTIST_DATA_COUNT ||
        works_count < WORKS_COUNT_MIN) {
      LWARN(STDERR_OUTPUT_ERROR_INPUT_DATA)
      fputs(ERROR_INPUT_DATA, stdout);
      return 1;
    } else {
      _LOGF("DBG", DEBUG_WORKS_COUNT_INPUT_OUTPUT, name, works_count)
    }

    int citations_count_array[works_count];

    for (uchar j = 0; j < works_count; ++j) {
      if (scanf(CITATIONS_COUNT_INPUT_FORMAT, citations_count_array + j) !=
              CORRECT_COUNT_OF_CITATIONS_COUNT ||
          citations_count_array[j] < CITATIONS_COUNT_MIN) {
        LWARN(STDERR_OUTPUT_ERROR_INPUT_CITATIONS_COUNT)
        fprintf(stdout, ERROR_INPUT_CITATIONS_COUNT);
        return 1;
      } else {
        _LOGF("DBG", DEBUG_CITATIONS_COUNT_INPUT_OUTPUT,
              citations_count_array[j])
      }
    }

    int hirsch_index = calc_hirsch_index(citations_count_array, works_count);
    

    get_inf(scientists_array, name, hirsch_index, i);
  }

  char strings_array[dataset_count][MAX_LETTERS_COUNT];
  convert_scientists_array_to_strings_array(scientists_array, strings_array, dataset_count);
  
  puts("");
  for (uchar i; i < dataset_count; ++i) {
    printf("%s\n", strings_array[i]);
  }


  puts("");
  // print_inf(scientists_array, dataset_count);
}