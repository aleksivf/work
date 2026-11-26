#include <stdio.h>

int main() {

    int start_number, finish_number;
    int count_of_correct_data = scanf("%x %x", &start_number, &finish_number);

//                  check of (correctness of data)
    if (count_of_correct_data != 2) {
        puts("Неверный ввод данных ! Введите 2 числа в шестнадцатиричной системе счисления.\n");
        return 1;
    }
    if (start_number < 32 || finish_number > 127) {
        puts("Введенные числа не соответствуют диапазону работы программы. Введите числа от 20(16) до 7F(16).\n");
        return 1;
    }



    printf("--------------------------\n|  DEC  |  HEX  | Symbol |\n--------------------------\n");

    for (int i = 0; i < finish_number - start_number + 1; i++) {
        int current_number = start_number + i;
        if (current_number == 127) {
            printf("| %-6d| %-6x|  DEL   |\n--------------------------\n", current_number, current_number);
        } else if (current_number == 32) {
            printf("| %-6d| %-6x|  NULL  |\n--------------------------\n", current_number, current_number);
        } else {
            printf("| %-6d| %-6x| %-7c|\n--------------------------\n", current_number, current_number, current_number);
        }
    }

}