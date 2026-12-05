cmake_minimum_required(VERSION 3.16)
project(Speculative_Execution LANGUAGES CXX)
add_executable(simulator cpp/main.cpp)
target_compile_features(simulator PRIVATE cxx_std_17)
