# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ native engine. Legal and defensive use only.
cmake_minimum_required(VERSION 3.20)
project(AhmNative LANGUAGES C CXX)

add_library(AhmNative SHARED src/ahm_native.cpp src/ahm_secure_compare.c)
target_include_directories(AhmNative PRIVATE include)
target_compile_features(AhmNative PRIVATE cxx_std_17)

# Avoid requiring users to install the MSVC runtime separately for this small native DLL.
if(MSVC)
    set_property(TARGET AhmNative PROPERTY MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")
endif()
target_compile_definitions(AhmNative PRIVATE AHM_NATIVE_EXPORTS)

set_target_properties(AhmNative PROPERTIES
    OUTPUT_NAME "AhmNative"
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
    LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
    ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
)

foreach(config Debug Release RelWithDebInfo MinSizeRel)
    string(TOUPPER "${config}" config_upper)
    set_target_properties(AhmNative PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY_${config_upper} "${CMAKE_BINARY_DIR}/bin"
        LIBRARY_OUTPUT_DIRECTORY_${config_upper} "${CMAKE_BINARY_DIR}/bin"
        ARCHIVE_OUTPUT_DIRECTORY_${config_upper} "${CMAKE_BINARY_DIR}/lib"
    )
endforeach()
