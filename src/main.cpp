#include <windows.h>

int CALLBACK WinMain(
	HINSTANCE hInstance,
	HINSTANCE hPrevInstance,
	LPSTR lpCmdLine,
	int nCmdShow
) {
	MessageBoxA(0, "This is D.A.N.!", "D.A.N.", MB_OK|MB_ICONINFORMATION);
	OutputDebugStringA("Hello i guess?\n");
	return 0;
}

