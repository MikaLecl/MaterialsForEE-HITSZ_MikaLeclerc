#include <stdio.h>

/* 定义结构体 date */
struct date
{
    int year;
    int month;
    int day;
};

/*==========================================
  1. 结构体变量作参数（值传递）
     → 深拷贝：函数内部修改不影响外部
==========================================*/
void FuncValue(struct date p)
{
    p.year  = 2000;
    p.month = 5;
    p.day   = 22;
}

/*==========================================
  2. 结构体变量作参数 + 返回结构体
     → 仍然是深拷贝，但返回值可获得修改结果
==========================================*/
struct date FuncReturn(struct date p)
{
    p.year  = 2001;
    p.month = 6;
    p.day   = 23;
    return p;
}

/*==========================================
  3. 结构体指针作参数（地址传递）
     → 浅拷贝：函数内部修改 = 修改外部结构体
==========================================*/
void FuncPointer(struct date *p)
{
    p->year  = 2002;
    p->month = 7;
    p->day   = 24;
}


int main()
{
    struct date d;

    /* 初始化 */
    d.year  = 1999;
    d.month = 4;
    d.day   = 23;

    printf("Before FuncValue:  %d/%02d/%02d\n", d.year, d.month, d.day);

    /* 1. 值传递 —— 不会改变 d */
    FuncValue(d);
    printf("After FuncValue:   %d/%02d/%02d\n", d.year, d.month, d.day);

    /* 2. 值返回 —— 可以得到修改结果 */
    d = FuncReturn(d);
    printf("After FuncReturn:  %d/%02d/%02d\n", d.year, d.month, d.day);

    /* 3. 地址传递 —— 改了 d 本体 */
    FuncPointer(&d);
    printf("After FuncPointer: %d/%02d/%02d\n", d.year, d.month, d.day);

    return 0;
}
