/**
 * @file test.c
 * @author your name (you@domain.com)
 * @brief 
 * @version 0.1
 * @date 2026-10-27
 * 
 * @copyright Copyright (c) 2026
 * 
 */



#include <stdio.h>
#define FLOAT_NUMBER_OUTPUT_FMT "%d.%d\n", (int)a, (int)(a*DIGITS_AFTER_POINT)%DIGITS_AFTER_POINT
#define DIGITS_AFTER_POINT 100000


int main() {

    float a = 7.53242432;

    printf(FLOAT_NUMBER_OUTPUT_FMT);
    // printf("%d %d\n", sizeof(double), sizeof(float));

}