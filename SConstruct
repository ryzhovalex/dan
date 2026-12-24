import os

TARGET_NAME = "dan"
MODES = ["raw", "debug", "release"]
mode = ARGUMENTS.get("mode", "release")
print(f"scons mode: {mode}")
if mode not in MODES:
    print("unsupported mode")
    Exit(1)

cxx_flags = ["/std:c++20", "/W4", "/diagnostics:color"]
link_flags = []
defines = ["WIN32", "_WINDOWS", "UNICODE", "_UNICODE"]

if mode == "debug":
    # Debug: no optimization, with debug info
    pdb_compile = f"int/{TARGET_NAME}.comp.pdb"
    pdb_link = f"bin/{TARGET_NAME}.pdb"
    cxx_flags.extend(["/Od", "/Zi", f"/Fd{pdb_compile}"])
    defines.extend(["_DEBUG"])
    link_flags.extend(["/DEBUG", f"/PDB:{pdb_link}"])
elif mode == "release":
    # Release: full optimization, no debug info
    cxx_flags.extend(["/O2"])
    defines.extend(["NDEBUG"])
    link_flags.extend(["/DEBUG:NONE"])
else:
    raise AssertionError


env = Environment(
	CXXFLAGS=cxx_flags,
	CPPDEFINES=defines,
	CPPPATH=["src", "include"],
	LIBS=["user32"],
	LIBPATH=[],
    LINKFLAGS=link_flags,
)
VariantDir("int", "src", duplicate=0)
sources = Glob("int/*.cpp")
env.Program(target=f"bin/{TARGET_NAME}", source=sources)

