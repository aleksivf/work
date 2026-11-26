typedef struct {
  char name[50];
  int hirsch_index;
} Scientist;

void make_Scientist_array(int dataset_count);

void get_inf(Scientist scientists_array[], char *name, int hirsch_index, int counter);

void print_inf(Scientist scientists_array[], int dataset_count);
  