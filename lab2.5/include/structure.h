typedef struct {
  char name[50];
  int hirsch_index;
} Scientist;

void make_Scientist_array(int dataset_count);

void print_inf(char scientists_array[][50], int dataset_count);

void add_scientist_inf_to_scientists_array(
    char name[], int hirsch_index, char scientists_array[][50], int scientist_number);
