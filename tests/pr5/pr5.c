#include <stdio.h>

int main() {
    int i = 1;
    char text[] = "%i ";
    printf(text, i);
    i = i + 68;
    printf(text, i);
    return 0;
}


