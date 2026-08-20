#include <windows.h>

void mainCRTStartup() {
    HANDLE hMutex = CreateMutexA(NULL, TRUE, "Local\\LenovoNarratorSpoofMutex");
    if (GetLastError() == ERROR_ALREADY_EXISTS) {
        if (hMutex) CloseHandle(hMutex);
        ExitProcess(0);
    }
    Sleep(INFINITE);
}