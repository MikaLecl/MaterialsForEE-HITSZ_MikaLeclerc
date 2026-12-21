# 实验一 mux 工程（红色 EGO1）

解压整个 mux 文件夹到纯英文、无空格路径，例如 D:/Verilog/mux，
然后使用 Vivado 打开 mux.xpr。不要只复制 .xpr 文件。

## 已完成的功能

- en=0：output_c=4'b1111。
- en=1、mux_sel=0：output_c=input_a+input_b。
- en=1、mux_sel=1：output_c=input_a-input_b。
- 输出为 4 位，仅保留低 4 位，不另行处理正负和溢出。

例如 15+1 输出 0，0-1 输出 15。
组合逻辑使用 always @(*) 和阻塞赋值，每个分支均对输出赋值。

## 文件

- mux.xpr：Vivado 工程，芯片 xc7a35tcsg324-1。
- src/mux.v：已完成的设计代码，设计顶层 mux。
- sim/mux_sim.v：指导书仿真激励，仿真顶层 mux_sim，额外提供 VCD 导出。
- data/pin.xdc：EGO1 引脚约束。
- property.json：Digital IDE 工程配置。
- .vscode/tasks.json：VS Code 的 Icarus 仿真任务和 Vivado 建工程任务。
- create_project.tcl：备用的 Vivado 原生建工程脚本。

## 输入输出

input_a[3:0] 接 SW3–SW0；input_b[3:0] 接 SW7–SW4。
en 接 SW_DIP0（T5）；mux_sel 接 SW_DIP1（T3）。
output_c[3:0] 接 LD2_3–LD2_0，LED 高电平点亮。

## 验证

运行 Run Behavioral Simulation。0、5、10、15、20、25、30、35、40、45 ns 的
output_c 预期十进制数依次为 15、15、1、2、12、5、1、0、4、3。
55 ns 仿真结束。

本机没有可用的 Vivado/Icarus Verilog，尚未进行实际 HDL 仿真、综合或上板验证。
已检查工程 XML、顶层配置以及打包后所有源文件的相对路径引用。
XPR 使用兼容旧版本的结构，新版 Vivado 若提示升级工程，可升级后保存。
如工程格式或运行策略无法加载，可在 Vivado 的 Tcl Console 中 source 本工程的
create_project.tcl，让当前版本的 Vivado 创建原生工程。

实验报告需根据实际仿真及上板结果撰写。最终作业按指导书提交 mux.v、pin.xdc
和学号_姓名.pdf；此压缩包用于迁移工程，不是最终作业提交包。
