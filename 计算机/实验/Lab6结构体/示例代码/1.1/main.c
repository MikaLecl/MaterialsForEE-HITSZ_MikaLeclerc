#include <stdio.h>

/* 使用 typedef 给 struct student 起别名 STUDENT */
typedef struct student
{
    long  studentID;
    char  studentName[20];
    char  studentSex;
    int   yearOfBirth;
    int   score[4];
} STUDENT;

int main()
{
    /* 1. 使用 struct student —— 正确 */
    struct student stuA;
    stuA.studentID = 1001;

    /* 2. 使用 STUDENT —— 正确 */
    STUDENT stuB;
    stuB.studentID = 1002;

    /* 3. 混合声明 —— 正确 */
    struct student stuC, stuD;
    STUDENT stuE, stuF;

    /* 4. 省略 struct 关键字 —— 错误！（除非你使用 typedef 得到的别名） */
    //student stuG;    //  错误：没有叫 student 的类型
    //struct stuH;     // 仅声明结构体标签，不使用则无错
    //struct stuH h;  // 错误：没有定义叫 stuH 的结构体类型

    printf("stuA ID = %ld\n", stuA.studentID);
    printf("stuB ID = %ld\n", stuB.studentID);

    return 0;
}
