#include <stdio.h>
int main()
{
    int a[5], i;
    printf("Input five numbers:");
    for (i=0; i<5; i++)
    {
       // scanf("%d", &a[i]);
        scanf("%d",(a+i));
    }
    for (i=0; i<5; i++)
    {
        //printf("%4d", a[i]);
        printf("%4d",*(a+i));

    }
    printf("\n");
    return 0;
}
