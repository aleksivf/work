CC=gcc
CFLAGS=-Iinclude -O2
TARGET=bin/prog
SOURCES=src/main.c src/problem.c src/structure.c
OBJECTS=build/main.o build/problem.o build/structure.o

all : $(TARGET)

$(TARGET) : $(OBJECTS)
	mkdir -p bin
	mkdir -p test
	$(CC) $(OBJECTS) -o $(TARGET)

build/%.o : src/%.c 
	mkdir -p build
	$(CC) $(CFLAGS) -c $^ -o $@

run : $(TARGET)
	./bin/prog 2>>log.txt

clean :
	rm -f build/*.o $(TARGET)

all-clean : 
	rm -rf bin build log.txt

reboot : all-clean all

abs-run : all-clean all run

test : $(TARGET)
	./bin/prog <./test/test_in.txt 2>>log.txt >./test/test_out.txt


.PHONY: all clean all-clean run abs-run reboot test