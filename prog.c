#include <stdio.h>

int main() {
    int i = 1;
    int total = 0;
    int max = 8;
    char num[] = "%i ";
    while(i){
        printf(num, total);
        total = total + 1;
        if(max < total){
                i = 0;
        }
    }
    return 0;
}
