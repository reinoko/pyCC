#!/bin/sh
nasm -f elf64 prog.s -o prog.o
gcc -no-pie prog.o -o final
