CC=gcc
CFLAGS=O2
TARGET=a.out
SRC=main.c calc.c
SRCDIR=src 
OBJDIR=build
OBJ=$(SRC:%.c=%.o)
SRCS=$(SRC:%=$(SRCDIR)/%)
OBJS=$(OBJ:%=$(OBJDIR)/%)

RMCMD=rm -f

ifeq ($(OS), Window_NT)
	RMCMD=del /f
endif

all: $(TARGET)

$(TARGET): $(OBJS)
	$(CC) $^ -o $@	

$(OBJDIR)/%.o: $(SRCDIR)/%.c 
	$(CC) -c $(CFLAGS) $^ -o $@

# main.o: main.c	
# 	$(CC) $^ -c $(CFLAGS) $^ -o $@

# calc.o: calc.c 
# 	$(CC) $^ -c $(CFLAGS) $^ -o $@

clean:
	$(RMCMD) $(TARGET)

cleanobj: 
	$(RMCMD) $(OBJS)

.PHONY: all clean
