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

#define MAX_LENGTH_STRING
    