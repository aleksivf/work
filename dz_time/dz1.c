#include <stdio.h>
#include <time.h>

int main() {

    time_t time_in_seconds;
    time(&time_in_seconds);
    struct tm *date;
    date = localtime(&time_in_seconds);

    printf("%02d.%02d.%02d", date -> tm_mday, date -> tm_mon, date -> tm_year + 1900);

}