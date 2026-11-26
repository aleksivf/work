#include <stdio.h>


bool is_leap_year(short year) {
    if ((year % 400 == 0) || (year % 4 == 0 && year % 100 != 0)) return 1;
    else return 0;
}

char get_days_in_month(char month, bool is_leap) {
    if (month == 2) {
        if (is_leap) {
            return 29;
        } else { return 28; };
    } else if (month < 8) {
        if (month % 2 == 0) { return 30; }
        else { return 31; }
    } else {
        if (month % 2 == 0) { return 31; }
        else { return 30; }
    }
}

int main() {

    char day, month;
    short year;

//    puts("Введите дату в формате ДД.ММ.ГГГГ\n");
    int count_of_correct_data = scanf("%hhd.%hhd.%hd", &day, &month, &year);
    
    if (count_of_correct_data != 3) { 
        puts("Ошибка ввода данных !!! Формат записи : ДД.ММ.ГГГГ\n");
        return 1;
    }

    if (month < 1 || month > 12) {
        puts("Неверный месяц ! Должно быть число от 1 до 12 !\n");
        return 1;
    }

    bool is_leap = is_leap_year(year);
    char days_in_month = get_days_in_month(month, is_leap);

    if (day < 1 || day > days_in_month) {
        printf("В этом месяце может быть от 1 до %hhd дней!\n", days_in_month);
        return 1;
    } 

    if (year < 0) {
        printf("Делать нечего ? Пиши год нормально !\n");
        return 1;
    }

//    printf("%02hhd.%02hhd.%hd - today\n%hhd days in month\n", day, month, year, days_in_month);

    if (day == days_in_month) {
        day = 1;
        if (month == 12) {
            month = 1;
            year++;
        } else { month++; }
    } else { day++; }

    printf("%02hhd.%02hhd.%hd\n", day, month, year);


}
