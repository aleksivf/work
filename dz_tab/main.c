#include "literals.h"
#include <stdio.h>

uchar find_line(uchar number) { return number / COUNT_OF_NUMBERS_IN_LINE; }

uchar calculate_distance_from_first_number_in_line(uchar number) {
  return number - COUNT_OF_NUMBERS_IN_LINE * find_line(number);
}

int main() {

  int start_number, finish_number;
  uchar count_of_correct_data = scanf(INPUT_FORMAT, &start_number, &finish_number);

  //                  check of (correctness of data)
  if (count_of_correct_data != REQUIRED_COUNT_OF_CORRECT_DATA) {
    fputs(ERROR_OF_INPUT_DATA ENDL, stderr);
    return 1;
  }
  if (start_number < MIN_NUMBER_OF_CORRECT_DATA ||
      finish_number > MAX_NUMBER_OF_CORRECT_DATA ||
      start_number > finish_number) {
    fputs(ERROR_OF_RANGE, stderr);
    return 1;
  }
  //------------------------------------------------

  puts(BASIS_OF_TABLE);

  uchar line_of_start_number = find_line(start_number);
  uchar line_of_finish_number = find_line(finish_number);
  uchar count_of_lines = line_of_finish_number - line_of_start_number + 1;
  uchar distance_of_start_num_from_first_number_in_line =
      calculate_distance_from_first_number_in_line(start_number);
  uchar distance_of_finish_num_from_first_number_in_line =
      calculate_distance_from_first_number_in_line(finish_number);

  //     when  start line = finish line :
  if (line_of_start_number == line_of_finish_number) {
    printf(NAME_OF_LINE, line_of_start_number);
    for (uchar i = 0; i < distance_of_start_num_from_first_number_in_line;
         i++, fputs(EMPTY_CELL, stdout));
    for (uchar i = 0; i < finish_number - start_number + 1; i++) {
      if (line_of_start_number < MIN_LINE_OF_VISIBLE_DATA ||
          line_of_start_number > MAX_LINE_OF_VISIBLE_DATA) {
        for (uchar j = 0; j < finish_number - start_number + 1;
             j++, fputs(CONTROL_CHARACTER, stdout));
        break;
      }
      if (i + start_number == DEL_CHAR_ASCII_CODE) {
        fputs(CONTROL_CHARACTER, stdout);
        continue;
      }
      printf(PRINTABLE_CHAR, i + start_number);
    }
    for (uchar i = 0;
         i < COUNT_OF_NUMBERS_IN_LINE -
                 distance_of_finish_num_from_first_number_in_line - 1;
         i++) {
      fputs(EMPTY_CELL, stdout);
    }
    puts(OUTPUT_END_LINE);
    return 0;
  }

  //        when count of lines > 1
  printf(NAME_OF_LINE, line_of_start_number);
  for (uchar i = 0; i < distance_of_start_num_from_first_number_in_line;
       ++i, fputs(EMPTY_CELL, stdout))
    ;
  if (line_of_start_number < MIN_LINE_OF_VISIBLE_DATA ||
      line_of_start_number > MAX_LINE_OF_VISIBLE_DATA) {
    for (uchar j = 0; j < COUNT_OF_NUMBERS_IN_LINE -
                            distance_of_start_num_from_first_number_in_line;
         ++j, fputs(CONTROL_CHARACTER, stdout))
      ;
  } else {
    for (uchar i = 0; i < COUNT_OF_NUMBERS_IN_LINE -
                            distance_of_start_num_from_first_number_in_line;
         ++i, printf(PRINTABLE_CHAR, i + start_number))
      ;
  }
  puts(ENDL OUTPUT_END_LINE ENDL);

  uchar current_start_of_line = COUNT_OF_NUMBERS_IN_LINE * line_of_start_number +
                              COUNT_OF_NUMBERS_IN_LINE;
  for (uchar i = 0; i < count_of_lines - 2; ++i) {
    printf(NAME_OF_LINE, line_of_start_number + 1 + i);
    if (line_of_start_number + 1 + i < MIN_LINE_OF_VISIBLE_DATA ||
        line_of_start_number + 1 + i > MAX_LINE_OF_VISIBLE_DATA) {
      for (uchar k = 0; k < COUNT_OF_NUMBERS_IN_LINE;
           ++k, fputs(CONTROL_CHARACTER, stdout));
    } else {
      for (uchar j = 0; j < COUNT_OF_NUMBERS_IN_LINE; j++) {
        if (j + current_start_of_line == DEL_CHAR_ASCII_CODE) {
          fputs(CONTROL_CHARACTER, stdout);
          continue;
        }
        printf(PRINTABLE_CHAR, j + current_start_of_line);
      }
    }
    current_start_of_line += COUNT_OF_NUMBERS_IN_LINE;
    puts(ENDL OUTPUT_END_LINE ENDL);
  }

  printf(NAME_OF_LINE, line_of_finish_number);
  uchar first_number_of_finish_line =
      (COUNT_OF_NUMBERS_IN_LINE * line_of_finish_number);
  if (line_of_finish_number < MIN_LINE_OF_VISIBLE_DATA ||
      line_of_finish_number > MAX_LINE_OF_VISIBLE_DATA) {
    for (uchar i = 0; i < distance_of_finish_num_from_first_number_in_line + 1;
         ++i, fputs(CONTROL_CHARACTER, stdout));
  } else {
    for (uchar i = 0; i < distance_of_finish_num_from_first_number_in_line + 1;
         ++i) {
      if (i + first_number_of_finish_line == DEL_CHAR_ASCII_CODE) {
        fputs(CONTROL_CHARACTER, stdout);
        continue;
      }
      printf(PRINTABLE_CHAR, i + first_number_of_finish_line);
    }
  }
  for (uchar i = 0; i < COUNT_OF_NUMBERS_IN_LINE -
                          distance_of_finish_num_from_first_number_in_line - 1;
       ++i, fputs(EMPTY_CELL, stdout))
    ;

  puts(ENDL OUTPUT_END_LINE);
  return 0;
}
