cmake_minimum_required(VERSION 3.15)

project(Prog VERSION 1.0.0 LANGUAGES C)

set(SRC src/main.c) 
add_executable(main ${SRC})
add_subdirectory(src/calc)
target_link_libraries(main calc)
