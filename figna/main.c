/**
 * @file main.c
 * @author Ivanov Alexander
 * @organization Б26-511
 * @version 2
 * @date 2026-10-23
 *



 Указатели и адресная арифметика в языке Си. Многобайтные целые числа.

    Указатели это переменные, которые содержат адрес на ячейку памяти. В
64-битной разрядной системе они занимают 8 байт. С ними можно совершать
арифметические действия, а именно разность (то есть можно найти расстояние между
адресаи обьектов). На практике те же массивы представляют из себя подряд идущие
адреса на значения. Также можно делать отклонения от адресов (+-), то есть
шагнуть вправо или влево. Вроде все, что надо знать про указатели.
Работа с указателями. чтобы узнать адрес переменной используют знак амперсанта (&).
Например чтобы узнать адрес переменной a пишут &a. Чтобы создать переменную - указатель, после 
типа значение ставят *, например int* a или сразу int* b = %b.

    Многобайтные целые числа - это числа, на которые выделяется больше памяти,
то есть у них больше максимальное значение. Например для int выделяется 4 байта,
то есть 8 * 4 бит = 32 бит - 32 ячеек для двочиного кода, всего положительные
комбинаций может быть по комбинаторике 2^32 = примерно 10^9. Например мы хотим
выделить больше памяти, тогда мы используем лексику long, которая увеличит вдвое
выделяемую память. Условно long int - 8 байт = 64 бита, то есть уже 64 ячейки,
следовательно положительных чисел уже 2^64 = порядка 10^19. Граница
отрицательных задается макросом в компиляторе как -TYPE_MAX-1.


 */
#define ERROR_TYPES_COUNT_OUTPUT_FMT                                           \
  "Неверный ввод количества товаров. Необходимо вводить число больше 0"
#define STDERR_ERROR_TYPES_COUNT_OUTPUT_FMT "Input error (types_items_count)"
#define ERROR_ITEM_DATA_OUTPUT_FMT                                                       \
  "Неверый ввод данных о товаре. Введите название (до 250 символов), цену " \
  "(очевидно >= "                                                                \
  "0), и количество ( >0 )"
#define STDERR_ERROR_ITEM_DATA_OUTPUT_FMT                                      \
  "Input error of data about item (item)"
#define TOTAL_SUM_OUTPUT_FMT                                                   \
  "\nОбщая сумма всех товаров: %f\n", total_prices_sum
#define MIN_PRICE_OUTPUT_FMT "Минимальная стоимость товара: %f\n", min_item_price
#define MAX_PRICE_OUTPUT_FMT                                                   \
  "Максимальная стоимость товара: %f\n", max_item_price
#define ITEM_DATA_OUTPUT_FMT "\nТовар %d\nНазвание товара: %s\nСтоимость товара: %lf\nКоличество товара: %d\n", \
    i + 1, items[i].name, items[i].price, items[i].items_count
#define MAX_LENGTH_STRING 251
#define CORRECT_DATA_ITEM_COUNT 3
#define MIN_ITEMS_COUNT 1
#define MIN_COUNT_OF_TYPES_ITEMS_COUNT 1

#include <float.h>
#include <limits.h>
#include <stdio.h>


typedef struct {
  char name[MAX_LENGTH_STRING];
  float price;
  int items_count;
} Item;

int main() {
  float max_item_price = INT_MIN;
  float min_item_price = INT_MAX;
  float total_prices_sum = 0;

  int types_items_count;
  int count_of_correct_data_types_count = scanf("%d", &types_items_count);
  if (count_of_correct_data_types_count != 1 || types_items_count < MIN_COUNT_OF_TYPES_ITEMS_COUNT ||
      types_items_count - INT_MAX > 0) {
    puts(ERROR_TYPES_COUNT_OUTPUT_FMT);
    fputs(STDERR_ERROR_TYPES_COUNT_OUTPUT_FMT, stderr);
    return 1;
  }

  Item items[types_items_count];
  for (int i = 0; i < types_items_count; ++i) {
    Item item;
    int count_of_correct_data_item =
        scanf("%250s %f %d", item.name, &item.price, &item.items_count);
    if (count_of_correct_data_item != CORRECT_DATA_ITEM_COUNT || item.price < 0 ||
        item.items_count < MIN_ITEMS_COUNT || item.price - INT_MAX > 0 ||
        item.items_count - INT_MAX > 0) {
      puts(ERROR_ITEM_DATA_OUTPUT_FMT);
      fputs(STDERR_ERROR_ITEM_DATA_OUTPUT_FMT, stderr);
      return 1;
    }
    if (item.price > max_item_price)
      max_item_price = item.price;
    if (item.price < min_item_price)
      min_item_price = item.price;
    total_prices_sum += item.price * item.items_count;
    items[i] = item;
  }

  printf(TOTAL_SUM_OUTPUT_FMT);
  printf(MIN_PRICE_OUTPUT_FMT);
  printf(MAX_PRICE_OUTPUT_FMT);

  for (int i = 0; i < types_items_count; printf(ITEM_DATA_OUTPUT_FMT), ++i)
    ;
}