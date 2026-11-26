/*
                                                        LAB 1
                                              variant 1 (snail in the bar)
*/

#include "literals.h"
#include <stdio.h>

int calculate_time_m_of_finishing(
    int distance, int speed, int negative_step,
    int total_time_h) {                            
 
  if (speed <= negative_step && total_time_h != 0) return RETURNMENT_NOT_FINISH;

  int hours_current = distance / speed;

  if (hours_current == ZERO) return MINUTES_PER_HOUR * (total_time_h) + (MINUTES_PER_HOUR * (distance % speed)) / speed;

  distance += hours_current * (negative_step - speed);
  total_time_h += hours_current;
  calculate_time_m_of_finishing(distance, speed, negative_step, total_time_h);

  return 0;
}

int main() {

  int distance, speed, negative_step, time_limit_h;
  int count_of_correct_data =
      scanf(INPUT_FORMAT, &distance, &speed, &negative_step, &time_limit_h);

  // check of correctness ------------------------------
  if (count_of_correct_data != REQUIRED_COUNT_OF_DATA) {
    fputs(ERROR_OF_DATA, stderr);
    return 1;
  }
  if (distance < MIN_NUMBER || speed < MIN_NUMBER ||
      negative_step < MIN_NUMBER || time_limit_h < MIN_NUMBER) {
    fputs(ERROR_OF_RANGE, stderr);
    return 1;
  }
  //----------------------------------------------------

  int time_of_finishing_m =
      calculate_time_m_of_finishing(distance, speed, negative_step, ZERO);

  if (time_of_finishing_m == -1) puts(OUTPUT_NOT_FINISH);
  else if (time_of_finishing_m <= time_limit_h * MINUTES_PER_HOUR) printf(OUTPUT_FINISH_BEFORE_DEADLINE, time_of_finishing_m / MINUTES_PER_HOUR);
  else printf(OUTPUT_FINISH_AFTER_DEADLINE, time_of_finishing_m / MINUTES_PER_HOUR);
  
  return 0;
}
