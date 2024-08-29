#include <stdio.h>

int main() {
    int reg = 69;
    int* point = &reg;
    char text[] = "%p: ";
    printf(text,point);
    return 0;
}
