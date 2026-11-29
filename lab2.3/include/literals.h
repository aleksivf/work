typedef unsigned char uchar;

#define STDERR_OUTPUT_ERROR_DATASET_COUNT_INPUT                                \
  "Неверный ввод количества наборов данных."
#define ERROR_DATASET_COUNT_INPUT                                              \
  "Неверный ввод. Введите целое число от 1 до 100." ENDL
#define STDERR_OUTPUT_ERROR_INPUT_DATA "Неверный ввод данных об ученом."
#define ERROR_INPUT_DATA                                                       \
  "Неверный ввод данных. \
Введите имя ученого и натуральное число, количество его работ." ENDL
#define STDERR_OUTPUT_ERROR_INPUT_CITATIONS_COUNT                              \
  "Неверный ввод количества цитирований."
#define ERROR_INPUT_CITATIONS_COUNT                                            \
  "Неверный ввод количества цитирований "                               \
  "работы." ENDL 
#define DEBUG_DATASET_COUNT_INPUT_OUTPUT                      \
  "Введено количество наборов данных - %d"
#define DEBUG_WORKS_COUNT_INPUT_OUTPUT                                         \
  "Введено имя и количество работ ученого - '%s', %d" //, \
// scientists_array[i].name, works_count
#define DEBUG_CITATIONS_COUNT_INPUT_OUTPUT                                     \
  "Введено количество цитирований работы - %d" // , citations_count_array[j]
#define CORRECT_COUNT_OF_DATASET_COUNT 1
#define CORRECT_SCIENTIST_DATA_COUNT 2
#define CORRECT_COUNT_OF_CITATIONS_COUNT 1
#define MAX_LETTERS_COUNT 50
#define ENDL "\n"
#define DATASET_COUNT_INPUT_FORMAT "%d"
#define DATA_INPUT_FORMAT " %49s %d"
#define CITATIONS_COUNT_INPUT_FORMAT "%d"
#define DATASET_COUNT_MIN 1
#define DATASET_COUNT_MAX 99
#define CITATIONS_COUNT_MIN 0
#define WORKS_COUNT_MIN 1
#define OUTPUT_FORMAT "%s: %d" ENDL
#define MAX_DIGITS_COUNT 3
#define NUMERAL_SYSTEM_BASE 10
typedef int (*__compar_fn_t)(const void *, const void *);
