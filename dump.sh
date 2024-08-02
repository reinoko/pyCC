#!/bin/sh
gcc -c -Wall -no-pie -fno-stack-protector prog.c -o prog.o
objconv -fnasm prog.o
