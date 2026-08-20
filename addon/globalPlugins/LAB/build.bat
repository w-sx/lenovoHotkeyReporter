windres version.rc -O coff -o version.res
gcc -Os -s -nostdlib -fno-asynchronous-unwind-tables Narrator.c version.res -lkernel32 -mwindows -o Narrator.exe