cmake_minimum_required(VERSION 3.15)

project(calc LANGUAGES C)

set(SRC src/calc.c) 
add_library(calc SHARED ${SRC})
target_include_directories(calc PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/../include/)
target_include_directories(calc PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR})
