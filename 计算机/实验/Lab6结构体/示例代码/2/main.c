#include <stdio.h>

/* 结构体 1：char → int → char */
typedef struct sample1
{
    char m1;   // 1 字节
    int  m2;   // 4 字节
    char m3;   // 1 字节
} SAMPLE1;

/* 结构体 2：char → char → int */
typedef struct sample2
{
    char m1;   // 1 字节
    char m3;   // 1 字节
    int  m2;   // 4 字节
} SAMPLE2;

int main()
{
    printf("sizeof(SAMPLE1) = %d\n", sizeof(SAMPLE1));
    printf("sizeof(SAMPLE2) = %d\n", sizeof(SAMPLE2));

    return 0;
}
