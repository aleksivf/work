typedef struct {
  char name[50];
  int hirsch_index;
} Scientist;

void make_Scientist_array(int dataset_count);

// void print_inf(Scientist scientists_array[], int dataset_count);

void write_inf_to_scientists_array(Scientist scientists_array[], char name[], int hirsch_index, int index);
  