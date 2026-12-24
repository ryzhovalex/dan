set shell := ["nu", "-c"]

target_name := "dan"

default: run

build mode="debug":
	scons mode={{mode}}

run mode="debug": (build mode)
	./bin/{{target_name}}

clean:
	rm -r bin/ int/


