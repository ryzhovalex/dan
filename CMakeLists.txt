cmake_minimum_required(VERSION 3.25)
project(dan VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# ---- Auto-collect sources and headers ----
# CONFIGURE_DEPENDS: re-glob on build if the file list changed
file(GLOB_RECURSE SRC_CPP     CONFIGURE_DEPENDS "src/*.cpp")
file(GLOB_RECURSE SRC_HEADERS CONFIGURE_DEPENDS "src/*.h" "src/*.hpp")

file(GLOB_RECURSE INC_HEADERS   CONFIGURE_DEPENDS "include/*.h" "include/*.hpp")
file(GLOB_RECURSE VENDOR_HEADERS CONFIGURE_DEPENDS "vendor/*.h" "vendor/*.hpp")

# ---- Target ----
add_executable(${PROJECT_NAME} WIN32
    ${SRC_CPP}
    ${SRC_HEADERS}
    ${INC_HEADERS}
    ${VENDOR_HEADERS}
)

target_compile_features(${PROJECT_NAME} PRIVATE cxx_std_20)

target_compile_definitions(${PROJECT_NAME} PRIVATE
    UNICODE
    _UNICODE
    WIN32_LEAN_AND_MEAN
    NOMINMAX
)

# ---- Include directories ----
target_include_directories(${PROJECT_NAME} PRIVATE
    src
    include
    vendor
)

# ---- Link libraries ----
target_link_libraries(${PROJECT_NAME} PRIVATE
    user32 gdi32 shell32 comctl32 ole32
)

if(MSVC)
    target_compile_options(${PROJECT_NAME} PRIVATE
        /W4
        /permissive-
        /Zc:__cplusplus
        /utf-8
        $<$<COMPILE_LANGUAGE:CXX>:/std:c++20>
    )
endif()
