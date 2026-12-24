import os

TARGET_NAME = "dan"
MODES = ["debug"]
mode = ARGUMENTS.get("mode", "debug")
if mode not in MODES:
    print("unsupported mode")
    Exit(1)

cxx_flags = ["/std:c++20", "/diagnostics:color"]
link_flags = []
defines = []

if mode == "debug":
    pdb_compile = f"int/{TARGET_NAME}.comp.pdb"
    pdb_link = f"bin/{TARGET_NAME}.pdb"
    cxx_flags.extend(["/Zi", f"/Fd{pdb_compile}"])
    link_flags.extend([f"/PDB:{pdb_link}"])
#elif mode == "release":
#    cxx_flags.extend(["/O2"])
#    link_flags.extend(["/DEBUG:NONE"])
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

