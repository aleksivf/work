#include "header.h"
#include "literals.h"
#include "logging.h"
#include <stdio.h>

int main() {

  int dataset_count;
  while (1) {
    int count_of_correct_dataset_count =
        scanf(DATASET_COUNT_INPUT_FORMAT, &dataset_count);
    clear_buffer();
    if (count_of_correct_dataset_count != 1 ||
        dataset_count > DATASET_COUNT_MAX ||
        dataset_count < DATASET_COUNT_MIN) {
      LWARN(STDERR_OUTPUT_ERROR_DATASET_COUNT_INPUT)
      fputs(ERROR_DATASET_COUNT_INPUT, stdout);
    } else {
      _LOGF("DBG", DEBUG_DATASET_COUNT_INPUT_OUTPUT, dataset_count)
      break;
    }
  }

  Scientist scientists_array[dataset_count];

  for (uchar i = 0; i < dataset_count; ++i) {
    char name[50];
    int works_count;
    while (1) {
      int count_of_correct_data = scanf(DATA_INPUT_FORMAT, name, &works_count);
      clear_buffer();
      if (count_of_correct_data != 2 ||
          works_count < WORKS_COUNT_MIN /* || works_count >= ?100? */) {
        LWARN(STDERR_OUTPUT_ERROR_INPUT_DATA)
        fputs(ERROR_INPUT_DATA, stdout);
      } else {
        _LOGF("DBG", DEBUG_WORKS_COUNT_INPUT_OUTPUT, name, works_count)
        break;
      }
    }
    int citations_count_array[works_count];
    for (uchar j = 0; j < works_count; ++j) {
      int count_of_correct_citations_count;
      count_of_correct_citations_count =
          scanf(CITATIONS_COUNT_INPUT_FORMAT, citations_count_array + j);
      clear_character();
      if (count_of_correct_citations_count != 1 ||
          citations_count_array[j] <
              CITATIONS_COUNT_MIN /* || citations_count_array[j] > 100 */) {
        LWARN(STDERR_OUTPUT_ERROR_INPUT_CITATIONS_COUNT)
        fprintf(stdout, ERROR_INPUT_CITATIONS_COUNT);
        --j;
        continue;
      }
      _LOGF("DBG", DEBUG_CITATIONS_COUNT_INPUT_OUTPUT, citations_count_array[j])
    }

    int hirsch_index = calc_hirsch_index(citations_count_array, works_count);
    // printf(OUTPUT_FORMAT, name, calc_hirsch_index(citations_count_array,
    // works_count));

    get_inf(scientists_array, name, hirsch_index, i);
  }

  puts("");

  print_inf(scientists_array, dataset_count);

  // for (uchar i = 0; i < dataset_count;
  //      printf(OUTPUT_FORMAT, name,
  //             scientists_array[i].hirsch_index),
  //            ++i)
  //   ;
}