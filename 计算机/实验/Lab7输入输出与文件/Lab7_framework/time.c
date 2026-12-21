#include <stdio.h>
#include <time.h>

int main() {
    // time_t 存储时间戳，C标准库中预定义的数据类型
    time_t rawtime;
    // struct tm 结构体存储分解后的时间，是C标准库中预定义的数据结构
    struct tm *timeinfo;

    char date[11]; // 存储格式化后的日期字符串
    char time_str[9]; // 存储格式化后的时间字符串

    // 1. 获取当前时间戳
    time(&rawtime); // 或者 time(NULL)

    // 2. 将时间戳转换为本地时间存储到结构体
    timeinfo = localtime(&rawtime);

    // 3. 将结构体格式化为字符串
    // %Y: 年, %m: 月, %d: 日, %H: 24小时制, %M: 分, %S: 秒
    strftime(date, sizeof(date), "%Y-%m-%d", timeinfo);

    printf("%s\n", date);

    strftime(time_str, sizeof(time_str), "%H:%M:%S", timeinfo);
    printf("%s\n", time_str);
    return 0;
}
