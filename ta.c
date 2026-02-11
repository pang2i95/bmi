#include <stdio.h>
int main(){

    int x,y,z,a;

    scanf("%d%d%d",&x,&y,&z);
    a = x+y+z;
    if (y < 10){
        printf("F");
    }
    else if (z < 10)
    {
        printf("F");
        
    }
    else if ( a >= 80 )
    {
       printf("A");
    }

    else if (a >= 70)
    {
        printf("B");
        
    }
    else if (a >= 60)
    {
        printf("C");
        
    }
    else if (a >= 50)
    {
        printf("D");
        
    }
     else if (a <= 49)
    {
        printf("F");
        
    }
    else
    return 0;

}