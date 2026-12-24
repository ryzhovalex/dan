set shell := ["nu", "-c"]
target_name := "dan"

build mode="Debug":
    cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE={{mode}}
    cmake --build build

run mode="Debug": (build mode)
    ./build/{{target_name}}.exe

