#include <stdio.h>

int main() {
    int a = 25;
    int b = 69;
    char mii[] = "wao";
    if(a < b){
    	int c = 60;
    	if(b < c){
    		printf(mii);
    	}
    	if(a < c){
    		mii[0] = 'm';
    		printf(mii);
    	}
    	
    	printf(mii);
    	mii[0] = 'h';
    }
    printf(mii);
    return 69;
}


