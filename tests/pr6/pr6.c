#include <stdio.h>

int main() {
    int i = 1;
    int total = 0;
    int aa = 0;
    int bb = 1;
    int max = 200;
    char num[] = "%i ";
    while(i){
    	if(max < total){
    		i = 0;
    	}
    	total = aa + bb;
    	printf(num, total);
    	aa = bb;
    	bb = total;
    	
    }
    return 0;
}
