#include <stdio.h>

int main() {
    int i = 1;
    int count = 0;
    int max = 2;
    char text[] = "I: %i ";
    while(i){
    	printf(text, count);
    	if(max < count){
    		i = 0;
    	}
    	count = count + 1;
    }
    return 0;
}


