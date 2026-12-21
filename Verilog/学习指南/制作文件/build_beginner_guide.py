from pathlib import Path
from xml.sax.saxutils import escape
import json, re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parent.parent
WORK=ROOT/'制作文件'
EX=WORK/'示例代码'
EX.mkdir(exist_ok=True)
OUT=ROOT/'Verilog基础语法与实验编写指南.pdf'
pdfmetrics.registerFont(TTFont('Body','C:/Windows/Fonts/msyh.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('Bold','C:/Windows/Fonts/msyhbd.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('Mono','C:/Windows/Fonts/consola.ttf'))
W,H=A4; M=48; CW=W-2*M
INK=colors.HexColor('#202833'); BLUE=colors.HexColor('#145778')
GRAY=colors.HexColor('#52606C'); LIGHT=colors.HexColor('#F0F4F7')
styles={
 'body':ParagraphStyle('body',fontName='Body',fontSize=11.5,leading=19,wordWrap='CJK',textColor=INK),
 'small':ParagraphStyle('small',fontName='Body',fontSize=10.5,leading=17,wordWrap='CJK',textColor=INK),
 'head':ParagraphStyle('head',fontName='Bold',fontSize=13,leading=21,wordWrap='CJK',textColor=BLUE),
 'cell':ParagraphStyle('cell',fontName='Body',fontSize=10.8,leading=17,wordWrap='CJK',textColor=INK),
}
c=canvas.Canvas(str(OUT),pagesize=A4)
c.setTitle('Verilog基础语法与实验编写指南｜从关键字到完整程序')
c.setAuthor('')
c.setSubject('零基础讲解；Verilog-2001；六项学期实验；EGO1')
n=0;y=0;records=[];toc=[];bottoms=[]
def rich(text):
 s=escape(text).replace('\n','<br/>')
 return re.sub(r'([A-Za-z0-9_]+|[\u4e00-\u9fff\]\)])([，。；：？！、）”]+)',r'<nobr>\1\2</nobr>',s)
def page(title,tag='从语法开始'):
 global n,y
 n+=1;y=H-105
 c.bookmarkPage('p'+str(n));c.addOutlineEntry(title,'p'+str(n),level=0)
 c.setFont('Body',8.5);c.setFillColor(GRAY)
 c.drawString(M,H-42,'VERILOG  /  零基础学习版')
 c.drawRightString(W-M,H-42,tag)
 c.setFillColor(BLUE);c.rect(M,H-54,CW,1.2,fill=1,stroke=0)
 c.setFillColor(INK);c.setFont('Bold',20)
 assert pdfmetrics.stringWidth(title,'Bold',20)<CW,title
 c.drawString(M,H-85,title)
 records.append('\n# '+title+'\n');toc.append((n,title))
def p(text,kind='body',gap=10):
 global y
 q=Paragraph(rich(text),styles[kind]);_,hh=q.wrap(CW,2000)
 q.drawOn(c,M,y-hh);y-=hh+gap;records.append(text+'\n')
def h(text):
 global y
 y-=2;p(text,'head',6)
def code(text,file=None,size=10.5):
 global y
 if file:p('文件：'+file,'small',5)
 text=text.strip('\n'); lines=text.splitlines();lead=size*1.3
 assert max(pdfmetrics.stringWidth(l,'Mono',size) for l in lines)<CW-40,(n,'code width')
 hh=len(lines)*lead+20
 c.setFillColor(LIGHT);c.roundRect(M,y-hh,CW,hh,4,fill=1,stroke=0)
 for j,line in enumerate(lines):
  yy=y-15-j*lead
  c.setFont('Mono',8);c.setFillColor(GRAY);c.drawRightString(M+21,yy,str(j+1))
  c.setFont('Mono',size);c.setFillColor(INK);c.drawString(M+31,yy,line)
 y-=hh+12;records.append('```verilog\n'+text+'\n```\n')
 if file:(EX/file).write_text(text+'\n',encoding='utf-8')
def table(rows,widths):
 global y
 vals=[[Paragraph(rich(str(v)),styles['cell']) for v in row] for row in rows]
 t=Table(vals,colWidths=[w*CW for w in widths])
 t.setStyle(TableStyle([
  ('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DEEBF2')),
  ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F6F8FA')]),
  ('LINEBELOW',(0,0),(-1,0),.6,BLUE),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#CCD6DD')),
  ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
  ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
 ]));_,hh=t.wrap(CW,2000);t.drawOn(c,M,y-hh);y-=hh+12
 records.extend([' | '.join(map(str,row)) for row in rows])
def box(text):
 global y
 q=Paragraph(rich(text),styles['body']);_,hh=q.wrap(CW-24,2000)
 c.setFillColor(LIGHT);c.roundRect(M,y-hh-18,CW,hh+18,4,fill=1,stroke=0)
 q.drawOn(c,M+12,y-hh-9);y-=hh+30;records.append(text+'\n')
def flow(labels):
 global y
 gap=18;ww=(CW-gap*(len(labels)-1))/len(labels)
 for i,label in enumerate(labels):
  xx=M+i*(ww+gap);c.setFillColor(LIGHT);c.setStrokeColor(BLUE)
  c.roundRect(xx,y-40,ww,40,4,fill=1,stroke=1)
  c.setFont('Body',11);c.setFillColor(INK);c.drawCentredString(xx+ww/2,y-25,label)
  if i<len(labels)-1:
   c.setStrokeColor(BLUE);c.line(xx+ww+3,y-20,xx+ww+gap-3,y-20)
   c.line(xx+ww+gap-7,y-16,xx+ww+gap-3,y-20)
   c.line(xx+ww+gap-7,y-24,xx+ww+gap-3,y-20)
 y-=54
def end():
 assert y>=49,(n,'page overflow',y)
 bottoms.append((n,round(y,1)))
 c.setStrokeColor(colors.HexColor('#CDD5DC'));c.line(M,39,W-M,39)
 c.setFont('Body',8.5);c.setFillColor(GRAY)
 c.drawString(M,24,'Verilog-2001 · 红色 EGO1 · 学习用')
 c.drawRightString(W-M,24,f'第 {n} 页')
 c.showPage()

page('Verilog 基础语法与实验编写指南','先理解每个词，再拼出电路')
p('适合有 C 语言基础、第一次学习 Verilog 的学生。本版先解释关键字和小片段，再逐步写成完整模块；不要求你一开始就看懂整页代码。')
h('你可以按这条顺序读')
flow(['信号是什么','关键字怎么用','完整程序','实验与验证'])
table([
 ['阅读阶段','内容与页码'],
 ['先认清基本概念','3-5 页：信号、语句、模块、输入和输出。'],
 ['重点理解四个词','6-10 页：wire、assign、reg、always，以及它们的配合方式。'],
 ['学会表达功能','11-14 页：if、begin/end、数字与位宽、运算符、case。'],
 ['亲手写完整程序','15-18 页：LED 跟随、mux、译码器。'],
 ['继续后续实验','19-29 页：时钟、寄存器、计数器、数码管、状态机、模块连接。'],
 ['会测试、会排错','30-35 页：testbench、波形、约束和课程规范。'],
 ['巩固与查阅','36-38 页：练习、答案、关键词速查与资料来源。'],
 ],[.30,.70])
box('阅读方法：每遇到一段代码，先预测输入为 0 和 1 时输出是什么，再看解释。不要把“能读出关键字”误当作“已经理解电路”。')
p('全文使用 .v 文件和 Verilog-2001 写法。中文用微软雅黑，代码用 Consolas；正文 11.5 磅，代码通常 10.5 磅。没有个人姓名、班级或学号信息。','small')
end()

page('本学期六项实验要学什么','学习地图')
p('指导书附录第 145 页列出了下面六项实验。实验一已有详细要求；后续实验在本指南中采用学习示例，接口和验收要求以老师后续任务为准。')
table([
 ['实验','先学会什么','本指南'],
 ['1. 组合电路','当前输入如何决定输出；译码与选择。','3-18 页'],
 ['2. 寄存器','何时记住输入，何时保持旧值。','19-21 页'],
 ['3. 计数器','每拍加一、到终值回零、暂停。','22-23 页'],
 ['4. 数码管控制器','段码表示数字，多位轮流显示。','24-25 页'],
 ['5. 状态机','用状态表示“等待、运行、完成”。','26-27 页'],
 ['6. 综合实验','多个模块连接起来，并分别验证。','28-35 页'],
 ],[.30,.49,.21])
h('先区分三类文字')
p('“完整文件”可以按给定文件名建立 .v 文件。“模块内片段”省略了外壳，需要放进 module 内。“错误示例”用于说明问题，不应直接拿来完成实验。')
h('三个词的提前解释')
p('RTL：描述信号如何运算、怎样在寄存器之间传送的设计代码。综合：把这种描述转换为硬件结构。testbench：在电脑仿真里给电路输入、检查输出的测试代码，不是下载到板上的功能电路。')
box('第一次学习先读到第 18 页即可动手做实验一。不必先学会状态机和所有高级语法。')
end()

page('1 先认识“信号”','先有对象，再有语法')
h('信号就是电路中正在传递的值')
p('把一个拨码开关接到 FPGA 输入，把一盏 LED 接到输出。开关对应的输入信号 sw 可以是 0 或 1，LED 对应的输出信号 led 也可以是 0 或 1。程序要描述的是二者的关系。')
flow(['开关 sw','FPGA 内部逻辑','LED led'])
table([
 ['输入 sw','希望得到的输出 led','观察到的结果'],
 ['0','0','LED 灭。'],
 ['1','1','LED 亮。'],
 ],[.23,.29,.48])
p('这个需求可以表达为“led 始终等于 sw”。它没有要求记住过去的开关位置，只与现在的输入有关，这叫组合逻辑。')
h('有些电路还需要“记住”')
p('如果要求“按时钟节拍记住开关位置，两个节拍之间保持不变”，就需要存储单元。这样既与输入有关，也与过去保存的值有关，叫时序逻辑。第 19 页以后再详细讲。')
h('与 C 最重要的差别')
p('C 程序通常描述处理器依次执行哪些动作。Verilog 描述的是哪些电路存在、它们怎样连接、在什么条件下更新。多条电路可以同时工作，不能假设整个 .v 文件按从上到下的顺序执行。')
box('先问：我想让输出跟着当前输入变，还是想让它记住某一时刻的输入？这个问题比选择 wire 还是 reg 更早。')
end()

page('2 一行代码里各部分是什么','声明、名字、赋值与标点')
code('''wire sw;
wire led;
assign led = sw;''')
p('这三行是模块内片段。前两行声明信号，最后一行规定输出关系。先看懂组成，不用急着背规则。')
table([
 ['部分','含义'],
 ['wire','关键字。告诉工具接下来声明的是一种连线型信号。'],
 ['sw、led','你起的信号名字。它们不是 Verilog 自带的单词。'],
 ['assign','关键字。建立一个持续有效的赋值关系。第 7 页详细讲。'],
 ['led = sw','左边是接收结果的信号，右边是被读取的值。'],
 [';','一条声明或赋值语句的结束标记。'],
 ],[.28,.72])
h('声明不等于赋值')
p('wire led; 只是在说明“有这样一个信号”。它没有说明 led 应该是 0 还是 1。assign led = sw; 才给出了 led 的值从哪里来。')
h('最先遵守的书写习惯')
p('名字区分大小写，led 和 LED 是两个不同的名字。用小写英文与下划线命名，例如 data_in；不要用空格或中文作信号名。代码标点使用英文半角字符。')
code('''// This is a one-line comment.
/* This is a block comment. */''')
p('注释不参与电路功能。// 后面直到本行结束都是注释；/* 与 */ 之间可以跨行。','small')
end()

page('3 module、input、output 是什么','给电路划边界')
p('module 表示“模块”，可以把它想成一个带接口的小电路盒。input 是流入这个盒子的信号，output 是从盒子送出的信号。一个完整设计可以只有一个模块，也可以连接多个模块。')
code('''module led_follow (
    input  wire sw,
    output wire led
);
    // Put the circuit description here.
endmodule''')
table([
 ['这一部分','怎样理解'],
 ['module led_follow','定义一个名为 led_follow 的电路模块，不是 C 函数调用。'],
 ['( ... );','模块的接口列表。端口之间用逗号分隔，最后一个后面不加逗号。'],
 ['input wire sw','sw 是本模块的输入，声明为 wire；模块内部读取它。'],
 ['output wire led','led 是本模块的输出，稍后由内部电路驱动。'],
 ['endmodule','模块定义结束。不要用 end 或花括号代替。'],
 ],[.34,.66])
p('这是外壳示例，led 还没有获得驱动，所以功能尚未完成。第 15 页会把它填成完整程序。')
box('“方向”和“类型”是两个问题：input/output 说明从模块边界往哪边传；wire/reg 说明这个信号在代码中怎样取得值。')
p('按课程要求，一个文件只写一个模块，文件名与模块名一致。因此这个模块放在 led_follow.v 中。','small')
end()

page('4 wire：给连接中的信号起名字','理解值从哪里来')
h('wire 用来表达连线上的值')
p('wire 可以理解为“由别处驱动的连接信号”。例如 sw 从外部进入模块，或者一个逻辑运算的结果通过连线送到 led。wire 自己不负责记住历史值。')
p('这里的“驱动”只是在问：谁提供并决定这条信号当前的值？例如 assign led = sw 中，led 的值由右侧的 sw 决定。','small')
code('''wire sw;
wire led;
assign led = sw;''')
p('这里 led 的驱动来源是 assign。sw=0 时 led=0；sw 改成 1 后，这个持续关系让 led 跟着变为 1。不能理解成“只在程序走到这一行时复制一次”。')
table([
 ['常见来源','例子'],
 ['模块外部输入','input wire sw：sw 的值由模块外部提供。'],
 ['连续赋值','assign led = sw：led 的值由右边的表达式决定。'],
 ['另一个模块的输出','用 wire 接收子模块输出，再传给本层其他电路。'],
 ],[.34,.66])
h('只有声明、没有来源，会怎样？')
code('''wire unused_signal;  // No driver in this fragment.''')
p('普通 wire 若没有任何驱动，在四态仿真中通常为 z，表示高阻、没有有效驱动。它不会因为写了 wire 就自动变成 0。第 33 页会讲如何查 x/z。')
box('判断 wire 的实用方法：这条信号由 assign、模块输入或子模块输出提供值，就用 wire。普通课程内部信号应只安排一个明确的驱动来源。')
end()

page('5 assign：持续说明“它等于什么”','关键字是 assign，两个 s')
code('''assign led = sw;''')
p('assign 的作用是连续赋值：持续让左侧信号等于右侧表达式。它通常用来写简单组合逻辑，放在 module 里面、always 外面。左侧通常声明为 wire。')
h('不仅能接线，也能写运算')
code('''assign led = ~sw;''')
p('~ 是按位取反。这里信号只有一位，所以 sw=0 时 led=1，sw=1 时 led=0。右侧表达式描述“计算什么”，assign 描述“这个关系持续有效”。')
table([
 ['写法','表示的关系'],
 ['assign led = sw;','led 跟随 sw。'],
 ['assign led = ~sw;','led 与 sw 相反。'],
 ['assign led = sw_a & sw_b;','两个开关都为 1 时，led 才为 1。'],
 ],[.51,.49])
p('上表是三种互相替代的方案，不要把三行同时用于同一个 led。否则会出现多个驱动来源，而不是 C 中“最后一条赋值覆盖前面”。')
h('与 C 的赋值怎样区分？')
p('C 中 x=y; 是一次执行动作。assign x=y; 则是始终存在的硬件关系。在仿真中，右侧变化会触发相应更新；真实电路还会有传播延迟，因此“跟随”不代表物理上零延迟。')
box('记住它的位置：assign 在模块内，与 always 并列；本课程不把 assign 写进 always 内。')
end()

page('6 reg：供过程语句赋值的变量','先不要把它等同于寄存器')
h('reg 首先是一种“可被过程赋值”的声明')
p('当你想在 always 里面用 if、case 等语句给某个信号赋值，Verilog-2001 要求该信号使用变量类型，常见写法就是 reg。它与 C 变量的读写方式有一点相似，但最终硬件含义还要看赋值发生的条件。')
p('可以先把 reg 当作 always 里能被写入的“结果变量”。仿真时它保留最近一次被赋的值；若输入每次变化都会触发重算，它就会随之更新，不会额外保存一拍。','small')
code('''reg led;

always @(*) begin
    led = sw;
end''')
p('暂时把 always @(*) 理解为“读取的输入改变时，重新执行里面的规则”。sw 一变，led 就更新；每次都会给 led 一个值。因此这段代码和 assign led = sw; 一样，描述组合关系，不需要真正的寄存器。')
h('为什么叫 reg，却不一定是寄存器？')
p('reg 是语言中的类型名称，不是一条“请制造寄存器”的命令。只有当赋值方式要求保存信息时，例如“仅在时钟上升沿更新，其他时间保持”，工具才据此建立存储单元。')
table([
 ['代码的更新规则','通常描述的硬件'],
 ['输入一变就重新计算，所有路径都赋值','组合逻辑。即使左侧声明为 reg，也没有必要保存旧值。'],
 ['只在时钟沿更新，其余时间保持','触发器或寄存器。第 19 页以后学习。'],
 ['组合过程某些路径不赋值','可能产生锁存器，通常是本课程应避免的漏写。'],
 ],[.49,.51])
box('先决定功能和更新时间，再按写法选类型。不要从“我想用 reg”开始倒推电路。')
end()

page('7 always：何时执行一组规则','一个过程块')
code('''always @(*) begin
    led = sw;
end''')
table([
 ['部分','意思'],
 ['always','定义一个反复响应事件的过程。不是只执行一次的普通语句。'],
 ['@(...)','事件控制：等到括号里规定的事件出现，再执行后面的语句块。'],
 ['*','此处表示自动考虑过程读取的相关信号；不用手工列出 sw 等输入。'],
 ['begin ... end','把里面的多条语句归为一组。本例只有一条，也可以保留。'],
 ['led = sw;','本次过程执行时，读取 sw，把该值写到 led。'],
 ],[.26,.74])
h('它怎样持续工作？')
p('在有输入事件触发后，过程执行里面的语句，然后再次等待下一次相关事件。没有 # 延时或时钟控制时，组合过程不会自动“每隔一段时间运行”。')
h('两个常见版本，含义完全不同')
code('''always @(*)                  // Combinational rule
always @(posedge clk)        // Rule at clock rising edges''')
p('这两行只是事件控制示意，不是完整程序。第一种适合当前输入决定当前输出；第二种只在时钟上升沿触发，适合保存数据。posedge 的具体含义在第 19 页解释。')
box('多个 always 块并行存在，不能靠它们在文件中的先后顺序传递步骤。块内部的语句有顺序，块与块之间不能当作 C 函数依次执行。')
end()

page('8 wire 与 reg：看同一功能的两种写法','解决最容易混淆的问题')
h('方案 A：用 assign 直接说明关系')
code('''wire led;
assign led = sw;''')
h('方案 B：用 always 写过程规则')
code('''reg led;
always @(*) begin
    led = sw;
end''')
p('两种写法都让 led 跟随 sw，都可以表示组合连接。差别首先是赋值的代码形式：连续赋值配 wire，过程赋值配 reg。不是“wire 只能传电、reg 一定能存一拍”。')
table([
 ['我要怎样给信号赋值？','采用什么声明？'],
 ['assign 的左侧','wire'],
 ['always 或测试代码 initial 的左侧','reg'],
 ['接收子模块 output 的外部信号','wire'],
 ['只被读取','看它的来源，不是看到右侧就强行改为 wire。'],
 ],[.72,.28])
p('例如 reg count 可以被 assign led = count[0]; 读取。reg 能出现在表达式右侧；wire 也能在 always 中被读取。限制重点在于“左侧是谁、由谁驱动”。')
box('同一个信号只选一种驱动方案。不要同时保留 A、B 两份代码。output wire 与 output reg 则是在输出端口声明中应用同一规则。')
end()

page('9 if、else 与 begin/end','把条件写成选择规则')
code('''always @(*) begin
    if (en == 1'b1) begin
        led = sw;
    end else begin
        led = 1'b0;
    end
end''')
p('这是模块内片段，en、sw 为输入，led 声明为 reg。1\'b1 就是“一位二进制 1”，1\'b0 就是一位 0；下一页会完整拆解数字写法。')
table([
 ['en','sw','led','走哪个分支'],
 ['0','0 或 1','0','else：关闭 LED。'],
 ['1','0','0','if：让 LED 跟随开关。'],
 ['1','1','1','if：让 LED 跟随开关。'],
 ],[.13,.20,.13,.54])
h('C 基础可以帮你，但注意标点')
p('if (...) 判断条件，== 比较是否相等；= 是赋值。begin/end 对应 C 中用于语句块的花括号。Verilog 的 { } 用于位拼接，不用于包住 if 的多条语句。')
h('为什么这里不能漏 else？')
p('en=0 时，如果没有 else，也没有其他赋值，过程就没有告诉 led 新值是什么。仿真变量会保留旧值；硬件可能因此需要锁存器。组合选择电路通常不该有这种记忆。')
box('本课程先统一采用完整 if/else；case 写 default。不要误认为“没写的情况默认输出 0”。')
end()

page('10 数字、位宽与总线怎样读','从一位扩展到多位')
code('''wire [3:0] input_a;
reg  [3:0] output_c;
// Example value: 4'b0101''')
p('[3:0] 表示一共有 4 位，编号为 3、2、1、0。多位信号常称为总线。最高位在左，最低位在右；0101 的十进制值是 0×8+1×4+0×2+1×1=5。')
table([
 ['写法','拆开读'],
 ["4'b0101",'4 是位数，单引号是分隔符，b 表示二进制，0101 是值。'],
 ["4'd5 / 4'h5",'同样是 4 位的 5；d 表示十进制，h 表示十六进制。'],
 ["8'hff",'8 位全 1。按无符号数解释为 255。'],
 ['input_a[0]','最低一位。input_a=0101 时，这一位是 1。'],
 ['input_a[3:2]','取高两位。input_a=0101 时，结果是 00。'],
 ],[.35,.65])
h('为什么不能忽略位宽？')
p('4 位只能保留 4 个二进制位。15+1=16，二进制为 10000，放进 4 位输出只能留下 0000。要保留进位，应先把操作数扩成 5 位再相加。')
code('''wire [4:0] full_sum;
assign full_sum = {1'b0, input_a} + {1'b0, input_b};''',size=10)
p('{1\'b0, input_a} 把一个 0 放在 input_a 左边，得到 5 位数。实验一明确不要求处理溢出，所以其 4 位输出只取低 4 位。','small')
end()

page('11 运算符：算什么与怎样连接','优先掌握常用的几种')
table([
 ['写法','作用与例子'],
 ['+、-','加减。4 位的 5+3 得到 1000；3-5 的低 4 位为 1110。'],
 ['~、&、|、^','按位非、与、或、异或。1010 & 1100 = 1000。'],
 ['!、&&、||','逻辑非、与、或，把整个数判断为真假，结果为 1 位。'],
 ['==、!=、<、>','比较，常放在 if 条件里。<= 在条件中也可表示“小于等于”。'],
 ['sel ? a : b','条件选择：sel 为 1 选 a，为 0 选 b，适合简单二选一。'],
 ['{a,b}','拼接：a 放高位，b 放低位。例如两个 4 位值拼成 8 位。'],
 ['<<、>>','左移、逻辑右移；移位结果可能丢位，需要先确认结果位宽。'],
 ],[.31,.69])
h('按位与、逻辑与不是一回事')
p('a=4\'b1010、b=4\'b0101 时，a & b=0000，因为对应位没有同时为 1；a && b=1，因为 a 和 b 整体都不是 0。初学阶段不要混用。')
h('负数需要约定解释方式')
p('普通 wire [3:0] 默认无符号，范围 0-15。声明为 wire signed [3:0] 后，按二进制补码解释，范围 -8 到 7。1110 在前者中是 14，在后者中是 -2。实验一用无符号输入，不要求处理正负。')
box('先写清楚位宽、符号与括号，再考虑更简短的表达式。复杂优先级不如显式括号容易读。')
end()

page('12 case：按多个取值分别处理','与 C 的 switch 对照')
code('''always @(*) begin
    case (sel)
        2'b00: led = 1'b0;
        2'b01: led = sw_a;
        2'b10: led = sw_b;
        default: led = 1'b0;
    endcase
end''')
p('此片段中 sel 为 2 位，led 为 reg。先读取 sel，再匹配某个分支；default 处理其余情况，包括这里没有单独列出的 11。')
table([
 ['与 C 的对照','Verilog 的做法'],
 ['switch (...)','写成 case (...)。'],
 ['case 常量:','直接写 常量:，不用再写 case 这个词。'],
 ['break;','不需要。普通 case 不会像 C 那样向后穿透。'],
 ['一个分支有多条语句','用 begin/end 包住这些语句。'],
 ['结束选择结构','使用 endcase。'],
 ],[.42,.58])
h('为什么保留 default？')
p('每个路径都说明输出值，便于避免漏赋值。在仿真中，信号还可能含 x（未知）或 z（高阻）。普通 case 按四态精确匹配，因此 default 也能给未列出的情况规定行为。')
box('只有两三条带优先级的条件时，用 if/else 很自然；按一个编码值选择多个结果时，case 通常更清楚。')
end()

page('13 第一个完整程序：开关控制 LED','把关键字拼在一起')
h('先确定功能，再确定写法')
p('需求：sw=0 时灯灭，sw=1 时灯亮。只需要 led 跟随 sw，所以用 assign；led 声明为 output wire。接口、功能语句、模块结尾加起来，就是完整设计。')
code('''module led_follow (
    input  wire sw,
    output wire led
);
    assign led = sw;
endmodule''','led_follow.v')
table([
 ['读到这里','应当理解为'],
 ['第 1 行','开始定义一个叫 led_follow 的模块。'],
 ['第 2-4 行','外部输入叫 sw，输出叫 led，二者均为 1 位。'],
 ['第 5 行','建立 led 跟随 sw 的持续关系。'],
 ['第 6 行','模块定义结束。'],
 ],[.28,.72])
h('怎样修改它来练习？')
p('把第 5 行右侧改成 ~sw，LED 就与开关相反。再添加第二个 input wire sw_b，将右侧改成 sw & sw_b，就变成两个开关同时打开才亮。每次只修改一个功能，再预测输出。')
box('完整的 .v 文件不等于已完成上板。还要在仿真中测试，并在 XDC 中把 sw、led 绑定到板上的真实引脚。第 30-34 页再做这一步。')
end()

page('14 第二个程序：先拆解 mux 需求','不要从空白编辑器开始猜')
p('实验一的 mux 根据使能和选择信号，输出 a+b、a-b 或全 1。它不是简单从 a、b 原值中选一个。')
table([
 ['信号','方向 / 位宽','用途'],
 ['en','输入，1 位','决定是否启用运算结果。'],
 ['mux_sel','输入，1 位','使能有效时，0 选加法，1 选减法。'],
 ['input_a、input_b','输入，各 4 位','参与加减法的数据。'],
 ['output_c','输出，4 位','驱动四个 LED，只保留结果低 4 位。'],
 ],[.34,.28,.38])
table([
 ['条件','输出'],
 ['en=0',"4'b1111，与选择和输入数据无关。"],
 ['en=1，mux_sel=0','input_a + input_b'],
 ['en=1，mux_sel=1','input_a - input_b'],
 ],[.45,.55])
h('再选择语言结构')
p('第一步：当前输入就能决定当前输出，不需要记忆，所以是组合逻辑。第二步：存在三种情况，用 if/else 容易表达。第三步：if/else 放在 always @(*) 中，因此 output_c 声明为 reg。第四步：三条路径全部给 output_c 赋值。')
box('选择 reg 的原因是“用 always 给输出赋值”，不是“输出需要记住上一次结果”。mux 在这里不需要寄存器。')
end()

page('15 完整 mux.v：按需求逐行写','实验一 · 完整文件')
code('''module mux (
    input  wire       en,
    input  wire       mux_sel,
    input  wire [3:0] input_a,
    input  wire [3:0] input_b,
    output reg  [3:0] output_c
);
    always @(*) begin
        if (en == 1'b0) begin
            output_c = 4'b1111;
        end else if (mux_sel == 1'b0) begin
            output_c = input_a + input_b;
        end else begin
            output_c = input_a - input_b;
        end
    end
endmodule''','mux.v')
h('沿着一次输入变化读这段代码')
p('设 en=1、mux_sel=0、a=0101、b=0011。第一个条件不成立，进入第二个分支，输出 1000，即 8。只把 mux_sel 改成 1，组合规则再次求值，进入最后一个分支，输出 0010，即 2。')
p('如果把 en 改为 0，先满足第一条条件，输出立即按组合规则变为 1111。后面的加减选择不再参与这次输出决定。')
h('与你的 EGO1 接线对应')
p('en 接 SW_DIP0，mux_sel 接 SW_DIP1；input_a[3:0] 接 SW3-SW0，input_b[3:0] 接 SW7-SW4。output_c[3:0] 接 LD2_3-LD2_0，高电平为亮。SW0、SW4 分别是 a、b 的最低位。','small')
end()

page('16 译码器：把真值表翻译成 case','实验一 · 完整文件')
code('''module decoder_38 (
    input  wire [2:0] en,
    input  wire [2:0] data_in,
    output reg  [7:0] data_out
);
    always @(*) begin
        if (en == 3'b100) begin
            case (data_in)
                3'd0: data_out = 8'b1111_1110;
                3'd1: data_out = 8'b1111_1101;
                3'd2: data_out = 8'b1111_1011;
                3'd3: data_out = 8'b1111_0111;
                3'd4: data_out = 8'b1110_1111;
                3'd5: data_out = 8'b1101_1111;
                3'd6: data_out = 8'b1011_1111;
                3'd7: data_out = 8'b0111_1111;
                default: data_out = 8'hff;
            endcase
        end else begin
            data_out = 8'hff;
        end
    end
endmodule''','decoder_38.v',size=10.3)
p('en=100 才使能有效；data_in 的值决定哪一位输出 0，其余位为 1。例如 data_in=2，输出 11111011。由于板上 LED 高电平点亮，所以第 2 位对应的灯灭，其他七盏亮。')
box('数字里的下划线只帮助阅读，不增加位数。译码器的“低有效输出”与 LED 的“高电平点亮”是两件事，必须一起考虑。')
end()

page('17 时钟与复位：从组合进入时序','寄存器为什么能记住值')
h('先想一个明确的需求')
p('希望 LED 只在统一节拍到来时记录开关状态，节拍之间不跟着开关变化。为此需要一个保存值的寄存器，以及一个告诉它“现在采样”的时钟。')
table([
 ['词语','初学者可以这样理解'],
 ['clk（时钟）','周期性在 0、1 之间变化的信号。'],
 ['posedge clk','clk 从 0 变到 1 的事件，叫上升沿。'],
 ['negedge clk','clk 从 1 变到 0 的事件，叫下降沿。'],
 ['rst_n（复位）','这里约定低电平有效；拉低时把状态恢复为已知值。_n 是命名约定。'],
 ],[.34,.66])
code('''always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        q <= 1'b0;
    end else begin
        q <= d;
    end
end''')
p('这是模块内片段，q 为 reg，d、clk、rst_n 为输入。rst_n 拉低会清零；复位无效时，只有时钟上升沿才把 d 存入 q。其他时间 q 保持。这次 reg 对应的是实际存储行为。')
p('这是异步复位。若敏感列表只写 @(posedge clk)，块内仍检查 rst_n，则是同步复位，只在上升沿生效。组合 mux 不需要复位；按课程要求，有状态 RTL 用复位初始化，不用 initial 代替。','small')
end()

page('18 = 与 <=：为什么不能随便换','把读旧值与更新分开')
h('组合过程用 =，时序过程用 <=')
p('= 是阻塞赋值：在同一过程内先写入左侧，后面的语句能读到刚写入的值。<= 是非阻塞赋值：先算右侧，再安排左侧更新，适合描述一批寄存器在同一个时钟沿采样。')
code('''// Inside a clocked always block, after reset handling:
stage_a <= data_in;
stage_b <= stage_a;''')
p('两条语句不是“先把新输入传入 a，再立即传入 b”。stage_b 读取的是时钟沿到来前的 stage_a。这就是两级寄存器，数据每拍向后移动一级。')
table([
 ['事件','沿前输入','沿后 a','沿后 b'],
 ['复位后','任意','0','0'],
 ['第 1 拍','5','5','0'],
 ['第 2 拍','9','9','5'],
 ['第 3 拍','2','2','9'],
 ],[.28,.24,.24,.24])
h('如果错误地都写成 = 呢？')
code('''stage_a = data_in;
stage_b = stage_a;''')
p('在同一块里，第二行会读到刚更新的 stage_a，无法正确表达预期的两级采样关系。不同块之间还可能因执行先后出现竞态。按课程规范区分两种赋值，能减少这类错误。')
box('<= 不等于“额外等待一个时钟”。它首先规定同一仿真时刻内怎样更新。数据延迟几拍，由寄存器级数和连接关系决定。')
end()

page('19 带使能的寄存器：完整写法','实验二的学习模型')
code('''module reg_en (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       en,
    input  wire [7:0] data_in,
    output reg  [7:0] data_out
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            data_out <= 8'd0;
        end else if (en == 1'b1) begin
            data_out <= data_in;
        end else begin
            data_out <= data_out;
        end
    end
endmodule''','reg_en.v')
p('优先级是复位、装入、保持。en=0 时，data_in 怎么变化都不装入；en=1 时，也只有时钟沿才装入。不要把 en、data_in 加进时序块的敏感列表。')
h('为什么这里“保持”是正确的？')
p('寄存器本来就需要保存状态。时序块里 data_out <= data_out 表示保持，省略保持分支也可推断保持。本指南按课程的 if/else 书写要求显式列出；组合块漏赋值与这里不是同一种情况。')
h('改成移位寄存器')
p('把装入语句改为 data_out <= {data_out[6:0], data_in[0]};，就变为每个有效时钟沿左移一位，把新的串行输入移入最低位。复位和保持分支不变。','small')
end()

page('20 计数器：每一拍做一次加法','实验三的学习模型')
code('''module counter10 (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       en,
    output reg  [3:0] count
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            count <= 4'd0;
        end else if (en == 1'b1) begin
            if (count == 4'd9) begin
                count <= 4'd0;
            end else begin
                count <= count + 4'd1;
            end
        end else begin
            count <= count;
        end
    end
endmodule''','counter10.v')
p('这个模块从 0 数到 9 再回 0，共 10 个状态。count 是保存当前数值的寄存器；加一和终值判断是决定下一值的组合运算。不是一条语句自己不停加，而是每个有效时钟沿加一次。')
h('最常见的两个错误')
p('终值写成 10：会数到 10，变成 11 个状态。位宽只写 3 位：最多表示 0-7，装不下 9。一般 N 个计数状态至少需要满足 2^位宽≥N，并且位宽至少为 1。')
box('测试时必须看到终值、回零、en=0 的保持和中途复位。只看到数字在变，还不能证明计数器正确。')
end()

page('21 让动作变慢：时钟使能','计数器怎样服务后续模块')
p('板上主时钟通常比人眼快得多。不要在 RTL 中写 #5 来等时间；用计数器每隔 N 拍产生一次使能，让其他寄存器仍用原来的主时钟，只在使能有效时更新。')
code('''// Module fragment: div_count is 4 bits, tick is wire.
assign tick = (div_count == 4'd9);

always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        div_count <= 4'd0;
    end else if (tick == 1'b1) begin
        div_count <= 4'd0;
    end else begin
        div_count <= div_count + 4'd1;
    end
end''')
p('这里每 10 拍会在采样沿看到一次 tick=1。后续模块可以写 if (tick == 1\'b1) 来更新。若频率能整除，则 N=主时钟频率/目标使能频率，计数终值为 N-1。')
h('不要把按键直接当时钟')
flow(['按键输入','同步','消抖','单拍脉冲'])
p('同步：用同一个主时钟下的寄存器接入异步输入，降低亚稳态传播概率。消抖：等机械触点稳定，避免一次按下被计多次。单拍脉冲：把一次稳定的按下转成只持续一拍的事件。')
p('两级同步不等于消抖，也不能保证多位数据跨时钟时一起采样正确。先使用课程要求的同步结构，复杂跨时钟处理留到后续。','small')
end()

page('22 数码管：段码到底是什么','实验四 · 先显示一个数字')
p('一个数码管由 a-g 七个发光段组成。段码就是七位开关，每一位决定对应的段亮或灭。先约定每一位接哪个段，才有“数字 0 的段码是多少”。')
code('''// Segment order: seg[6:0] = {g,f,e,d,c,b,a}
// EGO1: 1 turns a segment on, 0 turns it off.
// Digit 0: a,b,c,d,e,f on; g off -> 7'b0111111''',size=10)
p('EGO1 手册说明段选和位选均高电平有效，并有两组四位数码管、两套段线。不要套用 Minisys 的低有效段码。下面只译码十进制 0-9。')
code('''module seg_decode (
    input  wire [3:0] digit,
    output reg  [6:0] seg
);
    always @(*) begin
        case (digit)
            4'd0: seg = 7'b0111111;
            4'd1: seg = 7'b0000110;
            4'd2: seg = 7'b1011011;
            4'd3: seg = 7'b1001111;
            4'd4: seg = 7'b1100110;
            4'd5: seg = 7'b1101101;
            4'd6: seg = 7'b1111101;
            4'd7: seg = 7'b0000111;
            4'd8: seg = 7'b1111111;
            4'd9: seg = 7'b1101111;
            default: seg = 7'b0000000;
        endcase
    end
endmodule''','seg_decode.v',size=10)
p('这段代码只负责“数字→段码”。显示十进制 25 还需要先拆为 2 和 5，再选择在哪一位显示。小数点也要另外控制。','small')
end()

page('23 多位扫描：轮流显示各个数字','实验四 · 一组四位的学习模型')
p('一次只点亮一位，快速轮换便能看到多位同时显示。scan_tick 控制多久换一位；每四次换位完成一轮。digits 的每四位已经是一个数字，例如 16\'h1234。')
code('''module scan4 (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        scan_tick,
    input  wire [15:0] digits,
    output wire [6:0]  seg,
    output wire [3:0]  digit_en
);
    reg [1:0] scan_index;
    reg [3:0] digit_value;
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            scan_index <= 2'd0;
        end else if (scan_tick == 1'b1) begin
            scan_index <= scan_index + 2'd1;
        end else begin
            scan_index <= scan_index;
        end
    end
    always @(*) begin
        case (scan_index)
            2'd0: digit_value = digits[3:0];
            2'd1: digit_value = digits[7:4];
            2'd2: digit_value = digits[11:8];
            2'd3: digit_value = digits[15:12];
            default: digit_value = 4'd0;
        endcase
    end
    assign digit_en = 4'b0001 << scan_index;
    seg_decode u_seg_decode (
        .digit(digit_value), .seg(seg)
    );
endmodule''','scan4.v',size=10)
p('位选依次为 0001、0010、0100、1000。seg_decode 的连接写法见第 28 页。实板若重影，可增加关位选、换段码、再开位选的消隐阶段；物理位序以约束为准。','small')
end()

page('24 状态机：把“现在在做什么”存起来','实验五 · 先画转移关系')
p('若系统要经历等待、运行、完成三个阶段，就用一个寄存器记录当前阶段，称为 state。条件满足时，在时钟沿切换到下一阶段。无需像 C 那样写 while 忙等。')
flow(['IDLE 等待','RUN 运行','DONE 完成'])
table([
 ['当前状态','看见的条件','下一状态'],
 ['IDLE','start=0 / start=1','继续 IDLE / 进入 RUN'],
 ['RUN','finish=0 / finish=1','继续 RUN / 进入 DONE'],
 ['DONE','无条件','下一拍回到 IDLE'],
 ],[.25,.34,.41])
h('需要哪些信号？')
p('state：真正存储的当前状态。next_state：根据当前状态和输入，算出的下一状态。busy、done：告诉外部系统现在是在运行还是完成阶段。')
h('按三部分写，就不容易混乱')
table([
 ['部分','负责什么','赋值方式'],
 ['状态寄存器','在时钟沿把 next_state 存入 state。','时序 always，<='],
 ['转移规则','根据 state、start、finish 计算 next_state。','组合 always，='],
 ['输出规则','RUN 时 busy=1，DONE 时 done=1。','assign'],
 ],[.25,.47,.28])
box('这一页只是教学模型，不是正式实验五的指定题目。start、finish 先假定为同一时钟域内的信号；来自按钮时要先处理输入。')
end()

page('25 状态机：从图写成代码','实验五 · 完整文件')
code('''module control_fsm (
    input  wire clk,
    input  wire rst_n,
    input  wire start,
    input  wire finish,
    output wire busy,
    output wire done
);
    localparam [1:0] IDLE = 2'd0;
    localparam [1:0] RUN  = 2'd1;
    localparam [1:0] DONE = 2'd2;
    reg [1:0] state;
    reg [1:0] next_state;
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            state <= IDLE;
        end else begin
            state <= next_state;
        end
    end
    always @(*) begin
        case (state)
            IDLE: next_state = start ? RUN : IDLE;
            RUN:  next_state = finish ? DONE : RUN;
            DONE: next_state = IDLE;
            default: next_state = IDLE;
        endcase
    end
    assign busy = (state == RUN);
    assign done = (state == DONE);
endmodule''','control_fsm.v',size=10.1)
p('localparam 是模块内部固定的常量名；IDLE 等名字比直接写 0、1、2 更容易读。?: 是第 13 页学过的条件选择，这里与完整 if/else 表达相同的二选一关系。')
p('DONE 只持续一拍，因此 done 也是一拍。若 start 一直为 1，回到 IDLE 后可能再次启动；需要“按一次只启动一次”时，应先把按键变为单拍脉冲。','small')
end()

page('26 实例化：把模块接成更大的电路','综合实验的先修方法')
p('实例化是建立并连接一份子模块硬件。它不是 C 的函数调用，不存在“调用完才返回”。同一个模块实例化两次，就描述两份可以同时工作的电路。')
code('''module count_top (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       run_en,
    output wire [3:0] led
);
    wire [3:0] count_value;
    counter10 u_counter10 (
        .clk   (clk),
        .rst_n (rst_n),
        .en    (run_en),
        .count (count_value)
    );
    assign led = count_value;
endmodule''','count_top.v')
p('.count(count_value) 中，count 是子模块的端口名，count_value 是本层信号。子模块 output 的外部连接信号使用 wire，所以这里 count_value 是 wire。')
h('input 与 output 的类型为什么这样选？')
p('子模块 input 可以接父模块的 wire 或 reg，因为它只是读取外部送来的值。子模块 output 驱动父模块的一条连接，因此父模块用 wire 接收；即使子模块内部把这个输出声明为 reg，外层连接仍然用 wire。')
box('课程要求采用 .端口名(信号) 的命名连接。模块名是 counter10，实例名是 u_counter10；端口名、信号名与实例名不要混淆。')
end()

page('27 参数、数组与 for：按需再学','进阶语法，不妨碍先完成实验一')
h('parameter 与 localparam')
code('''module reg_bank #(
    parameter WIDTH = 8
)(
    input wire [WIDTH-1:0] data_in
);
    localparam DEPTH = 4;
    // Teaching shell only; no storage behavior yet.
endmodule''')
p('parameter 是可以在实例化时改写的结构常量，例如用 #(.WIDTH(16)) 创建 16 位版本。localparam 是模块内部固定常量。它们不是运行时不断变化的变量。上面只是参数语法外壳。')
h('数组与向量')
code('''reg [7:0] data_word;       // One 8-bit value
reg [7:0] data_mem [0:7];  // Eight 8-bit values''')
p('data_mem[3] 选第 3 号元素；data_mem[3][0] 选该元素最低位。多个数组元素最终用寄存器还是存储器实现，还取决于访问方式。')
h('for 不会自动制造多个时钟周期')
code('''// Inside a clocked reset branch; integer index declared.
for (index = 0; index < 8; index = index + 1) begin
    data_mem[index] <= 8'd0;
end''',size=10)
p('固定循环可以展开成多条赋值，一次复位就清除所有元素，不是每拍清一个。按课程规范，用可静态确定的边界，优先写各次迭代独立的赋值；不要用运行时变量决定 RTL 循环次数。')
box('需要“每拍处理一个元素”，应设计计数器或状态机。integer 可用作必要的循环索引，不建议随意代替有明确位宽的数据。')
end()

page('28 testbench：输入从哪里来？','电脑里的测试环境')
p('功能模块只描述电路关系，不会自己产生拨码开关动作。testbench 就是在仿真里扮演开关和时钟，给输入不同值，并观察输出。')
code('''`timescale 1ns/1ps
module mux_sim ();
    reg        en;
    reg        mux_sel;
    reg  [3:0] input_a;
    reg  [3:0] input_b;
    wire [3:0] output_c;
    mux u_mux (
        .en(en), .mux_sel(mux_sel),
        .input_a(input_a), .input_b(input_b),
        .output_c(output_c)
    );
    initial begin
        en = 1'b0;
        mux_sel = 1'b0;
        input_a = 4'd5;
        input_b = 4'd3;
        #5 en = 1'b1;
        #5 mux_sel = 1'b1;
        #5 $finish;
    end
endmodule''','mux_sim.v')
p('本页是便于入门的简化激励，不替代指导书第 49 页要求的十组输入。0-5ns 应输出 15；5-10ns 输出 8；10-15ns 输出 2。')
p('测试输入在 initial 内赋值，所以声明为 reg；被测模块的输出由 wire 接收。testbench 自己不需要外部端口。它作为仿真顶层，mux 仍作为被测功能模块。')
box('initial 从仿真开始执行一次；#5 等待 5 个时间单位；$finish 结束仿真。它们用于测试，不用于本课程的上板功能 RTL。')
end()

page('29 自动检查：不要只看波形在动','测试中的 task 与 !==')
code('''`timescale 1ns/1ps
module mux_check ();
    reg [9:0] stimulus;
    wire [3:0] result;
    mux u_mux (
        .en(stimulus[9]), .mux_sel(stimulus[8]),
        .input_a(stimulus[7:4]), .input_b(stimulus[3:0]),
        .output_c(result)
    );
    task check;
        input [9:0] value;
        input [3:0] expected;
        begin
            stimulus = value;
            #1;
            if (result !== expected) begin
                $display("FAIL got=%h expect=%h",
                         result, expected);
                $finish;
            end
        end
    endtask
    initial begin
        check(10'b0_0_0101_0011, 4'd15);
        check(10'b1_0_0101_0011, 4'd8);
        check(10'b1_1_0101_0011, 4'd2);
        check(10'b1_1_0011_0011, 4'd0);
        $display("PASS: 4 checks");
        $finish;
    end
endmodule''','mux_check.v',size=10.1)
p('task 把“设置输入、稍等、比较输出”的重复动作打包。stimulus 的各位按 en、sel、a、b 拆开连接；数字里的下划线只是分组。')
p('!== 会把 x/z 也作为可比较的状态，因此遇到未知输出也能报错。#1 留出仿真更新时间；四组测试通过只是基本检查，不是覆盖所有输入。','small')
end()

page('30 时序仿真：先产生时钟和复位','用寄存器练习采样与保持')
code('''`timescale 1ns/1ps
module reg_en_sim ();
    reg clk;
    reg rst_n;
    reg en;
    reg [7:0] data_in;
    wire [7:0] data_out;
    reg_en u_reg_en (
        .clk(clk), .rst_n(rst_n), .en(en),
        .data_in(data_in), .data_out(data_out)
    );
    initial clk = 1'b0;
    always #5 clk = ~clk;
    initial begin
        rst_n = 1'b0;
        en = 1'b0;
        data_in = 8'd0;
        #2;
        @(negedge clk);
        rst_n = 1'b1;
        en = 1'b1;
        data_in = 8'd5;
        @(posedge clk); #1;
        $display("load: %d", data_out);
        @(negedge clk);
        en = 1'b0;
        data_in = 8'd9;
        @(posedge clk); #1;
        $display("hold: %d", data_out);
        $finish;
    end
endmodule''','reg_en_sim.v',size=10.1)
p('1ns 是时间单位、1ps 是精度；#5 翻转一次 clk，所以周期为 10ns。@(negedge clk) 表示等到下降沿再继续，用来避开被测寄存器的上升沿采样时刻。')
p('15ns 装入 5，16ns 打印 5；20ns 关闭使能并把输入改为 9，25ns 保持，26ns 仍打印 5。采样后 #1 再观察，避免在非阻塞赋值尚未更新时读取旧值。','small')
end()

page('31 波形出问题时，按什么顺序查？','先找来源，再查逻辑')
table([
 ['现象','含义与检查顺序'],
 ['x：未知','变量未初始化、复位没生效、输入已经含 x，或存在多驱动。先看最早出现 x 的来源。'],
 ['z：高阻','普通 wire 没有驱动，或者子模块端口漏接。先核对信号来源与连接。'],
 ['始终不变','先查复位是否一直有效、使能是否关闭、时钟是否变化，再检查运算。'],
 ['计数变化太慢','仿真时间可能不够。测试时缩小计数参数，或延长仿真时间。'],
 ['仿真正确，上板错误','查顶层、器件型号、引脚位序、有效电平、时钟约束和时序报告。'],
 ],[.26,.74])
h('指导书十组 mux 激励的预期结果')
table([
 ['时间 / ns','预期输出'],
 ['0-10','f，即 15；5ns 改选择信号也不变。'],
 ['10、15、20、25 起','依次为 1、2、c、5。c 为十六进制 12。'],
 ['30、35、40、45 起','依次为 1、0、4、3；55ns 结束。'],
 ],[.39,.61])
p('这张表对应原指导书的十组激励，不是第 30 页的三组简化激励。阅读波形前先确认使用的是哪份测试代码，不能拿不同输入的波形互相对照。')
box('报告应说明“何时、什么输入、什么输出、是否符合预期”。绿色波形不代表一定正确；截图要保留完整信号名和关键变化。')
end()

page('32 从代码到上板：文件各管什么？','Vivado 与 XDC')
table([
 ['内容','作用'],
 ['Design Sources 中的 .v','功能电路，顶层选实际连接板上接口的模块。'],
 ['Simulation Sources 中的 .v','输入激励和检查，仿真顶层选测试模块。'],
 ['pin.xdc','将顶层端口绑定到器件引脚，并设置电平标准和必要的时钟约束。'],
 ['.xpr','Vivado 工程文件，组织并引用上述文件。'],
 ],[.43,.57])
p('红色 EGO1 使用 xc7a35tcsg324-1。先仿真，再添加完整约束，运行综合、实现、生成比特流并下载。综合会把代码变成硬件；实现负责放置布线等步骤。')
code('''set_property PACKAGE_PIN T5 [get_ports {en}]
set_property IOSTANDARD LVCMOS33 [get_ports {en}]
set_property PACKAGE_PIN R1 [get_ports {input_a[0]}]
set_property IOSTANDARD LVCMOS33 [get_ports {input_a[0]}]''',size=9.7)
p('这是 XDC/Tcl 语法，不是 Verilog。端口名必须与顶层一致；总线位使用花括号保护方括号。示例只约束了两根信号，其他使用的端口也必须正确约束。')
code('''# Only for a real 100 MHz clock connected to port clk:
create_clock -name clk -period 10.000 [get_ports {clk}]''',size=9.8)
p('10ns 对应 100MHz，必须按实际主时钟设置。create_clock 不会生成时钟；还须绑定真实时钟引脚。无时钟的组合 mux 不需要人为加时钟。','small')
box('实验一提交 mux.v、pin.xdc 和报告 PDF，按指导书打包，不提交整个工程。RTL Analysis 与 Synthesis schematic 要分别查看，后者不是 Device 图。')
end()

page('33 课程规范：把理解落实到写法','指导书第 38-41 页')
table([
 ['方面','应采用的写法'],
 ['文件与模块','一文件一模块；文件名与模块名相同；小写英文；任务指定名字优先。'],
 ['命名','信号小写，多词下划线；参数和宏大写；低有效用 _n；clk、rst 作时钟复位前缀。'],
 ['位宽','向量用 [高位:0]；常量写位宽；核对运算和端口连接的宽度。'],
 ['组合逻辑','always @(*) 配 =；if/else 与 case/default 完整赋值；无需复位。'],
 ['时序逻辑','边沿触发，配 <=；敏感列表只含时钟和必要的异步复位；不用 initial 初始化 RTL。'],
 ['单一驱动','同一变量只在一个 always 赋值；不要混合多个赋值来源。'],
 ['块的职责','一个块负责一个信号或一组相同类型行为的信号；不混合组合与时序赋值。'],
 ['同步设计','统一时钟边沿；敏感列表不写表达式；除异步复位外不混用正负边沿。'],
 ['连接与参数','命名端口连接；不留无意悬空端口；可改参数放端口表前，内部常量用 localparam。'],
 ['循环与等待','RTL 不用 wait/forever/repeat/while；for 用常量边界；避免无必要的 integer。'],
 ],[.23,.77])
p('本指南排版习惯：每级缩进 4 个空格、端口一行一个、运算符两侧留空格、注释解释用途。“4 空格”是建议，不是指导书规定的唯一缩进宽度。','small')
end()

page('34 练习：先预测，再写代码','从关键字到六项实验')
table([
 ['练习','你应能回答'],
 ['1. 声明与驱动','wire led; 是否已经让 led 为 0？还缺什么？'],
 ['2. wire 与 reg','assign led=sw 与 always @(*) 中 led=sw，左侧分别声明什么？硬件功能是否一定不同？'],
 ['3. always 与条件','组合 if 只有 en=1 的赋值，en=0 未写，会自动清零吗？'],
 ['4. mux','a=5、b=3 时，加法、减法、使能无效分别是什么？'],
 ['5. 寄存器','复位后 en=0，输入连续变化，输出应如何？'],
 ['6. 计数器','模 6 计数最少几位，终值是多少？'],
 ['7. 数码管','按 {g,f,e,d,c,b,a} 顺序写数字 1 的段码。'],
 ['8. 状态机','第 27 页的 DONE 状态持续几拍？start 长时间为 1 会怎样？'],
 ],[.27,.73])
h('给每项实验设计边界用例')
p('组合电路：各模式、0、最大值。寄存器：复位、装入、保持。计数器：终值前后、回零、暂停。扫描：所有位选和段码。状态机：等待、每条转移、重复启动。')
box('做完后，用一句话解释每个输出“由谁驱动、几位、什么时候变”。如果这三个问题说不清，先不要急着上板。')
end()

page('35 练习答案与重新检查的方法','用答案核对理解，不只核对数字')
table([
 ['题号','答案与理由'],
 ['1','没有。声明只建立信号，值需要明确驱动；普通无驱动 wire 在仿真中通常为 z。'],
 ['2','前者 wire，后者 reg。两者都可描述 led 跟随 sw 的组合关系，不因 reg 这个词就产生寄存器。'],
 ['3','不会自动清零。仿真保留旧值，综合可能需要锁存器；补全组合赋值路径。'],
 ['4','加法 1000（8）；减法 0010（2）；使能无效 1111（15）。'],
 ['5','保持复位后的值。en=0 不装入新输入；en=1 也要到时钟沿才采样。'],
 ['6','至少 3 位；从 0 到 5，终值是 3\'d5。写终值 6 会多出一个状态。'],
 ['7','0000110，仅 b、c 段点亮。该答案依赖既定段序和 EGO1 的高有效极性。'],
 ['8','DONE 保持一拍。start 持续为 1 时，返回 IDLE 后可能再次启动。'],
 ],[.11,.89])
h('如果答案与波形不一致')
p('先核对激励是否真按预期送入，再看复位和使能；随后检查信号类型、驱动归属、位宽与更新时间。不要第一反应就换 = 或 <= 试运气。')
box('wire/reg 解释的是赋值与连接方式；组合/时序解释的是硬件是否保存状态。它们相关，但不是一一对应的两组词。')
end()

page('36 关键字速查与资料依据','以后忘了就回到这一页')
table([
 ['关键字','一句话记忆'],
 ['module / endmodule','定义一个带接口的电路模块。'],
 ['input / output','定义信号相对模块的方向。'],
 ['wire','由连接或连续赋值驱动的信号。'],
 ['reg','可在过程块中赋值的变量，不自动等于寄存器。'],
 ['assign','持续建立左侧等于右侧表达式的关系。'],
 ['always @(*)','相关输入变化时执行的组合过程规则。'],
 ['always @(posedge clk)','在时钟上升沿执行的时序规则。'],
 ['begin / end','把多条过程语句组成一个块。'],
 ['initial','测试中从仿真开始执行一次的过程。'],
 ],[.43,.57])
h('指导书的查阅位置')
p('第 38-41 页：课程编码规范。第 47-50 页：译码器、mux 与提交要求。第 51 页：波形分析。第 75-89 页：仿真与报错排查。第 128-130 页：EGO1 开关、LED 和数码管。第 145 页：六项学期实验安排。页码均指合并 PDF 的连续页序。','small')
p('参考资料：《数字逻辑设计-完整交互指导书.pdf》。后续寄存器、扫描和状态机等为教学模型，正式接口与检查用例应按老师的详细任务调整。','small')
p('本次对讲解、示例结构和预期值进行了核对，尚未在 Vivado 中编译、综合或上板验证。使用完整文件前请运行相应仿真；片段与错误示例不能直接当作独立工程。','small')
end()

assert n==38,(n,'expected page count')
c.save()
(WORK/'指南正文.md').write_text('\n'.join(records),encoding='utf-8')
(WORK/'目录.json').write_text(json.dumps(toc,ensure_ascii=False,indent=2),encoding='utf-8')
(WORK/'版面检查.json').write_text(json.dumps(bottoms,ensure_ascii=False),encoding='utf-8')
r=PdfReader(OUT);assert len(r.pages)==38
assert not r.metadata.author
for i,pg in enumerate(r.pages,1):
 txt=pg.extract_text();assert f'第 {i} 页' in txt
 assert len(txt)>150
print('PDF:',OUT)
print('Pages:',len(r.pages),'Bytes:',OUT.stat().st_size)
print('Lowest content bottom:',min(bottoms,key=lambda t:t[1]))
