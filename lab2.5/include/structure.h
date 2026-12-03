typedef struct {
  char name[50];
  int hirsch_index;
} Scientist;

char* scientist_inf_to_string(Scientist scientist, char scientist_inf[]);

void write_inf_to_scientists_array(Scientist scientists_array[], char name[], int hirsch_index, int index);
