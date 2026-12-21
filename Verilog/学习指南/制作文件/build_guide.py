from pathlib import Path
from xml.sax.saxutils import escape
import re, json
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'Verilog基础语法与实验编写指南.pdf'
SRC = ROOT / '制作文件'
EX = SRC / '示例代码'
EX.mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Song', 'C:/Windows/Fonts/simsun.ttc', subfontIndex=0))
pdfmetrics.registerFont(TTFont('Hei', 'C:/Windows/Fonts/simhei.ttf'))
pdfmetrics.registerFont(TTFont('Code', 'C:/Windows/Fonts/consola.ttf'))
W,H=A4; M=48; CW=W-2*M
NAVY=colors.HexColor('#183650'); TEAL=colors.HexColor('#167D8D')
GRAY=colors.HexColor('#52616F'); LIGHT=colors.HexColor('#F0F5F8')
styles={
 'body':ParagraphStyle('b',fontName='Song',fontSize=10.5,leading=17,wordWrap='CJK',textColor=NAVY),
 'small':ParagraphStyle('s',fontName='Song',fontSize=9.3,leading=14,wordWrap='CJK',textColor=NAVY),
 'head':ParagraphStyle('h',fontName='Hei',fontSize=12.3,leading=19,wordWrap='CJK',textColor=TEAL),
}
c=canvas.Canvas(str(OUT),pagesize=A4)
c.setTitle('Verilog基础语法与实验编写指南｜从C语言到六项学期实验')
c.setAuthor('')
c.setSubject('Verilog-2001；组合电路、寄存器、计数器、数码管、状态机与综合设计')
n=0; y=0; contents=[]; alltext=[]

def start(title, tag='基础语法'):
 global n,y
 n+=1; y=H-100
 c.bookmarkPage(f'p{n}'); c.addOutlineEntry(title,f'p{n}',level=0)
 c.setFillColor(TEAL); c.rect(M,H-46,24,3,fill=1,stroke=0)
 c.setFont('Song',8.5); c.drawString(M+34,H-46,'VERILOG / 从 C 语言到硬件设计')
 c.setFillColor(GRAY);c.drawRightString(W-M,H-46,tag)
 c.setFillColor(NAVY);c.setFont('Hei',20);c.drawString(M,H-79,title)
 contents.append((n,title));alltext.append(f'\n# {n:02d} {title}\n')

def p(text,kind='body',gap=8):
 global y
 para=Paragraph(escape(text).replace('\n','<br/>'),styles[kind])
 _,h=para.wrap(CW,2000)
 para.drawOn(c,M,y-h);y-=h+gap
 alltext.append(text+'\n')

def h(text):
 global y
 y-=3;p(text,'head',5)

def code(text,filename=None,size=9.1):
 global y
 if filename:p('文件：'+filename,'small',gap=4)
 text=text.strip('\n');lines=text.splitlines();lead=size*1.35
 maxw=max(pdfmetrics.stringWidth(line,'Code',size) for line in lines)
 assert maxw<CW-36,(n,'code too wide',maxw)
 height=len(lines)*lead+18
 c.setFillColor(LIGHT);c.roundRect(M,y-height,CW,height,5,fill=1,stroke=0)
 for i,line in enumerate(lines):
  c.setFont('Code',7);c.setFillColor(colors.HexColor('#8DA3B2'))
  c.drawRightString(M+21,y-13-i*lead,str(i+1))
  c.setFont('Code',size);c.setFillColor(NAVY)
  c.drawString(M+30,y-13-i*lead,line)
 y-=height+10;alltext.append('```verilog\n'+text+'\n```\n')
 if filename:(EX/filename).write_text(text+'\n',encoding='utf-8')

def table(rows,widths):
 global y
 data=[[Paragraph(escape(str(t)),styles['small']) for t in row] for row in rows]
 t=Table(data,colWidths=[CW*w for w in widths])
 t.setStyle(TableStyle([
  ('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DCEBF0')),
  ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F7F9FB')]),
  ('LINEBELOW',(0,0),(-1,0),.7,TEAL),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D6E0E8')),
  ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
  ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7)]))
 _,hh=t.wrap(CW,2000);t.drawOn(c,M,y-hh);y-=hh+12
 alltext.extend([' | '.join(map(str,row)) for row in rows])

def note(text):
 p('记住：'+text,'small')

def flow(labels):
 global y
 gap=16; bw=(CW-gap*(len(labels)-1))/len(labels);bh=39
 for i,label in enumerate(labels):
  xx=M+i*(bw+gap);c.setStrokeColor(TEAL);c.setFillColor(LIGHT)
  c.roundRect(xx,y-bh,bw,bh,5,fill=1,stroke=1)
  c.setFillColor(NAVY);c.setFont('Hei',10);c.drawCentredString(xx+bw/2,y-23,label)
  if i<len(labels)-1:
   c.setStrokeColor(TEAL);c.line(xx+bw+2,y-20,xx+bw+gap-3,y-20)
   c.line(xx+bw+gap-6,y-17,xx+bw+gap-3,y-20)
   c.line(xx+bw+gap-6,y-23,xx+bw+gap-3,y-20)
 y-=bh+14

def end():
 assert y>49,(n,'content exceeds page',y)
 c.setStrokeColor(colors.HexColor('#D6E0E8'));c.line(M,39,W-M,39)
 c.setFillColor(GRAY);c.setFont('Song',8)
 c.drawString(M,25,'学习用指南 · Verilog-2001 · 红色 EGO1')
 c.drawRightString(W-M,25,f'{n:02d} / 29')
 c.showPage()

start('Verilog 基础语法与实验编写指南','基础语法与实验实践')
p('面向有一定 C 语言基础、从零开始学习 Verilog 的学生。以你的课程指导书为依据，将语法、硬件含义和实验写法放在一起解释。')
h('你将学会什么')
p('读懂并编写组合电路、寄存器和计数器；理解数码管扫描和状态机；用 testbench 检查结果；按照课程规范组织模块、命名信号、选择赋值方式和连接端口。')
flow(['读懂需求','画出硬件','编写 RTL','仿真验证'])
h('按问题查阅')
table([
 ['想解决的问题','页码'],
 ['本学期六项实验分别需要什么？','02'],
 ['Verilog 与 C 的区别，模块和数据怎么写？','03-07'],
 ['assign、always、if、case；译码器和 mux','08-10'],
 ['寄存器、复位、非阻塞赋值、计数与使能','11-14'],
 ['EGO1 数码管、动态扫描、状态机','15-18'],
 ['模块连接、参数、数组、循环和综合设计','19-20'],
 ['仿真激励、自动检查、波形和故障定位','21-23'],
 ['Vivado 与引脚约束、课程编码规范','24-25'],
 ['练习、自查答案、语法速查和资料定位','26-29'],
 ],[.79,.21])
h('使用范围')
p('采用 .v 文件和 Verilog-2001 写法，不混入 logic、always_comb、always_ff 等 SystemVerilog 语法。完整模块注明文件名；“片段”需要放入相应模块内。',gap=6)
p('实验一依据指导书的具体要求讲解。实验二至六依据附录实验安排补充先修知识；示例是学习模型，后续正式接口、验收用例和综合实验题目以老师发布的详细任务为准。','small')
end()

start('01 本学期实验与学习路线','六项实验总览')
p('指导书附录第 145 页列出六项实验，共 20 学时。以下将每项实验映射到需要先掌握的语法和设计方法。')
table([
 ['课程实验','学时 / 分值','先掌握什么'],
 ['1. Vivado使用与组合电路','2 / 6','module、端口、位宽、assign、always @(*)、if/case、组合仿真。'],
 ['2. 寄存器','2 / 6','posedge、复位、<=、使能保持、移位寄存器、逐拍分析。'],
 ['3. 计数器','2 / 18','终值比较、回零、参数、位宽、时钟使能、边界测试。'],
 ['4. 数码管控制器','4 / 20','段码译码、位扫描、低速使能、显示数据选择、板卡极性。'],
 ['5. 状态机','4 / 10','状态寄存器、next_state、组合转移、输出逻辑、状态覆盖。'],
 ['6. 综合实验','6 / 40','模块拆分、端口连接、统一时钟复位、输入处理、联调验证。'],
 ],[.36,.16,.48])
h('推荐的学习顺序')
p('第一轮读第 03-10 页，亲手重写译码器和 mux。第二轮读第 11-14 页，先画时钟表，再写寄存器和计数器。第三轮读第 15-20 页，将小模块拼成显示和控制系统。仿真与编码规范贯穿每一轮。')
h('学会的标准')
p('每写一段 RTL，都能回答：输入与输出各几位？这是组合逻辑还是时序逻辑？什么事件使输出改变？哪些情况下保持旧值？在仿真里如何证明边界条件正确？')
note('本指南不推测实验六的具体题目。按键、扫描与控制示例是通用准备，不把它们写成尚未提供的正式作业要求。')
end()

start('02 从“执行程序”转向“描述电路”','C 语言迁移')
table([
 ['C 中的常见思维','Verilog 中应怎样理解'],
 ['程序按语句顺序运行','模块、assign、不同 always 块并行存在；块内部仍有语句执行顺序。'],
 ['变量存一份数据','信号有确定的位宽；可表示连线，也可参与描述存储单元。'],
 ['函数被调用才执行','实例化创建一份硬件连接，实例持续工作，不是按次调用。'],
 ['for 循环花多次执行时间','可综合的固定次数循环通常展开成硬件，不自动花多个时钟。'],
 ['延时函数让 CPU 等待','RTL 中要用时钟和计数器计时；#5 用于仿真，不是上板延时。'],
 ],[.38,.62])
h('同一份数据可以同时走两条电路')
code('''wire [3:0] sum_value;
wire [3:0] diff_value;
assign sum_value  = input_a + input_b;
assign diff_value = input_a - input_b;''')
p('两条 assign 是两条同时有效的关系。input_a 或 input_b 改变，两路组合逻辑都会重新计算；不是先“执行完加法”才开始“执行减法”。实际硬件还存在传播延迟。')
h('组合与时序是最重要的分界')
flow(['组合：当前输入','决定当前输出'])
flow(['时序：当前状态 + 输入','时钟沿更新状态'])
p('mux 和译码器不需要记忆，所以没有时钟与复位。寄存器、计数器和状态机需要保存信息，必须设计时钟、复位以及下一拍如何变化。')
note('仿真器用事件调度模拟并行硬件。理解“什么时候计算、什么时候更新”比只背关键字更重要。')
end()

start('03 一个模块的完整外壳','module 与标点')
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
p('文件名为 mux.v，模块名为 mux。input/output 是从模块内部向外看的方向；[3:0] 表示 4 位；端口列表中用逗号分隔，最后一个端口后不加逗号，列表以 ); 结束。')
table([
 ['语法','与 C 对照及使用要点'],
 ['begin / end','将多条过程语句组成一组；相当于 C 的语句块花括号。end 后通常不加分号。'],
 ['{ ... }','位拼接，不是 C 的语句块。'],
 ['// 与 /* ... */','分别为单行和多行注释。建议解释功能、极性和边界条件。'],
 ['大小写与分号','大小写敏感；声明与赋值后加分号。不要写 if (条件);。'],
 ],[.3,.7])
note('module/endmodule 包住整个电路；always 的 begin/end 包住一个过程块，两者不能互换。')
end()

start('04 wire、reg 与总线','数据与驱动关系')
p('先问“谁给这个信号赋值”，再决定声明类型。Verilog-2001 中 wire 是网络类型，reg 是过程赋值的变量类型；reg 这个名字并不能单独决定综合出寄存器。')
table([
 ['用途','本课程的声明方式'],
 ['被 assign 驱动，或接收子模块输出','wire；同一普通内部信号只安排一个驱动来源。'],
 ['在 always / initial 中被赋值','reg；initial 这里只用于 testbench。'],
 ['本模块输入端口','input wire；在模块内部读取，不给它赋值。'],
 ['组合 always 的输出','output reg；若所有路径完整赋值，仍是组合逻辑。'],
 ['时钟沿 always 的输出','output reg；描述由时钟控制的存储状态。'],
 ],[.49,.51])
code('''wire       enable;
wire [7:0] data_bus;
reg  [3:0] count;

wire       least_bit;
wire [3:0] high_part;
assign least_bit = data_bus[0];
assign high_part = data_bus[7:4];''')
h('如何读位号')
p('[7:0] 有 8 位，宽度为 7-0+1；bit 7 是最高位，bit 0 是最低位。data_bus[7:4] 取高四位，data_bus[0] 取最低位。课程要求向量降序排列且最低位为 0。')
h('不要让两处争夺同一个输出')
p('一个 reg 只能由一个 always 块赋值。一个信号也不要同时由 assign 和过程块驱动，或同时接两个子模块输出。多驱动不是“后写覆盖前写”的软件赋值。')
note('input 可以在外层接 wire 或 reg；output 在外层用 wire 接收。端口内的类型和外层连接信号的类型是两个不同层次。')
end()

start('05 常量、四态与数据位宽','每一位都有含义')
table([
 ['写法','含义'],
 ["4'b0101 / 4'd5 / 4'h5",'均是 4 位的数值 5；b、d、h 分别代表二、十、十六进制，o 为八进制。'],
 ["8'hff",'8 位全 1；无符号解释为 255。'],
 ["10'b1_0_0101_0011",'下划线只帮助阅读，不占位：en、选择、a、b 共 10 位。'],
 ["1'bx / 1'bz",'x 为未知，z 为高阻。普通课程内部逻辑出现它们时先检查驱动与复位。'],
 ],[.44,.56])
h('小于结果所需位宽，会丢失高位')
code('''wire [3:0] low_sum;
wire [4:0] full_sum;
assign low_sum  = input_a + input_b;
assign full_sum = {1'b0, input_a} + {1'b0, input_b};''')
p('a=15、b=1 时，low_sum 为 0000，full_sum 为 10000。扩宽操作数再运算，可以清楚地保留进位。实验一明确不要求处理溢出，因此其 4 位输出只保留低 4 位。')
h('signed 要显式说明')
code('''wire signed [3:0] signed_a;
wire signed [7:0] signed_ext;
assign signed_ext = {{4{signed_a[3]}}, signed_a};''')
p('无符号 4 位范围是 0 到 15；有符号 4 位二进制补码范围是 -8 到 7。上例复制符号位，实现显式符号扩展。拼接表达式本身按无符号处理，混合有符号与无符号运算时应统一声明、位宽和转换。')
p('实验一的 input_a/input_b 没有 signed，因此按无符号处理。3-5 的低 4 位是 1110，按实验输出解释为 14；不能直接把 LED 上的 1110 当作十进制 -2。')
note('尽量写带位宽的常量。裸写 1 等无尺寸整数常量通常至少 32 位，会影响表达式位宽和符号传播；参数与循环索引另按用途处理。')
end()

start('06 运算符：像 C，但要留意位宽','常用语法速读')
table([
 ['类别','写法','读法 / 易错点'],
 ['算术','+ - * / %','加减乘除和取余；硬件成本不同，/ 和 % 不能默认当作廉价操作。'],
 ['按位','& | ^ ~','对对应位运算，产生多位结果。'],
 ['逻辑','&& || !','把整个操作数判断为真假，结果为 1 位；不要与按位运算混用。'],
 ['归约','&bus、|bus、^bus','一个操作数：所有位与、所有位或、所有位异或，结果为 1 位。'],
 ['比较','== != < <= > >=','用于条件；<= 出现在赋值位置时还有非阻塞赋值含义。'],
 ['仿真比较','=== !==','把 x/z 也当作可比较的状态；自动检查时常用 !== 检出未知值。'],
 ['移位','<< >> >>>','左移、逻辑右移、算术右移；>>> 对 signed 左操作数才作符号填充。'],
 ['选择','cond ? a : b','按条件选择两个表达式，通常描述多路选择器。'],
 ['拼接 / 重复','{a,b} / {4{bit}}','连接位向量 / 重复若干次；拼接最左侧放在结果的高位。'],
 ],[.18,.28,.54])
code('''// Assume a = 4'b1010, b = 4'b1100
assign bit_and  = a & b;       // 4'b1000
assign bool_and = a && b;      // 1'b1
assign all_one  = &a;          // 1'b0
assign any_one  = |a;          // 1'b1
assign joined  = {a, b};       // 8'b1010_1100''')
p('上述片段中 bit_and 应声明为 4 位 wire，joined 为 8 位，其余输出为 1 位 wire。移位不会凭空保证保留额外高位；需要更宽结果时先显式扩宽。')
note('即使记得 C 的优先级，也优先写括号，例如 (en == 1\'b1) && (count == 4\'d9)。不要用复杂表达式考验阅读者。')
end()

start('07 描述组合逻辑的两种写法','assign 与 always @(*)')
h('写法一：简单关系用连续赋值')
code('''module mux2 (
    input  wire sel,
    input  wire data_a,
    input  wire data_b,
    output wire data_y
);
    assign data_y = sel ? data_b : data_a;
endmodule''','mux2.v')
p('assign 放在模块内部、always 外部。只要右侧相关信号变化，连续赋值就维持新的输出关系，不需要在软件意义上再次“调用”。')
h('写法二：分支较多用组合过程块')
code('''// Equivalent body, but declare data_y as output reg.
always @(*) begin
    if (sel == 1'b1) begin
        data_y = data_b;
    end else begin
        data_y = data_a;
    end
end''')
p('@(*) 自动收集该组合逻辑所读取的相关信号。使用阻塞赋值 =；在每一条可能路径中给输出赋值。不要遗漏 else，否则可能要求输出保留旧值，综合出不想要的锁存器。')
h('错误示例：组合逻辑没有说明 en=0 时输出什么')
code('''// Wrong for a combinational mux:
always @(*) begin
    if (en == 1'b1) begin
        data_y = data_a;
    end
end''')
note('“没有赋值”不等于“自动为 0”。本课程组合块完整写 if/else，case 加 default；不要用复位来弥补组合块漏赋值。')
end()

start('08 case 与 3-8 译码器','实验一 · 完整示例')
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
endmodule''','decoder_38.v')
h('与 C 的 switch 有什么不同？')
p('case 后用 endcase 结束。没有 C 的逐分支向下穿透，不需要 break。某个分支包含多条语句时用 begin/end 包住。这里所有分支都赋值，所以描述组合电路。')
h('如何从真值表翻译成代码')
p('先判断使能，再按 data_in 选中一位输出 0，其余位为 1。en=100 且 data_in=2 时，data_out=11111011。EGO1 的 LED 为高电平亮，因此对应 LED2 熄灭，其余七盏亮。')
p('普通 case 精确匹配四态值。即使已列出 0 到 7，default 仍有助于明确输入含 x/z 时的行为。初学阶段不要用 casex 掩盖未知值。')
note('译码器“低电平有效”描述逻辑输出，不意味着板上 LED 低电平点亮；必须把逻辑功能和外设电气极性分开看。')
end()

start('09 把 mux 的需求变成 RTL','实验一 · 读懂完整过程')
p('第 04 页给出可直接使用的 mux.v。它不是单纯从 a、b 中选一个，而是从 a+b、a-b 两种运算结果中选择，并带一个优先级更高的使能控制。')
table([
 ['en','mux_sel','output_c','含义'],
 ['0','0 或 1',"4'b1111",'使能无效，输出固定全 1。'],
 ['1','0','input_a + input_b','使能有效，选择加法。'],
 ['1','1','input_a - input_b','使能有效，选择减法。'],
 ],[.12,.18,.36,.34])
h('读代码时按这四步检查')
p('① 接口：en、mux_sel 各 1 位，a、b、c 各 4 位。② 类型：输出在 always 中赋值，所以声明 reg。③ 结构：无时钟，写 always @(*)。④ 完整性：en=0、加法、减法三条路径全部给 output_c 赋值。')
h('你的 EGO1 实验接线')
table([
 ['逻辑信号','板上资源','如何读数'],
 ['en / mux_sel','SW_DIP0 / SW_DIP1','en=0 时无效；en=1 后，sel=0 加、sel=1 减。'],
 ['input_a[3:0]','SW3 到 SW0','SW0 是最低位，权值分别为 8、4、2、1。'],
 ['input_b[3:0]','SW7 到 SW4','SW4 对应 input_b[0]。'],
 ['output_c[3:0]','LD2_3 到 LD2_0','亮为 1；例如 1000 表示 8。'],
 ],[.29,.29,.42])
p('5+3：a=0101，b=0011，en=1，sel=0，输出 1000。只将 sel 改为 1，得到 0010，即 5-3=2。使能改为 0，输出应变成 1111。')
note('en 的极性来自需求，不由变量名自动决定；rst_n 的 _n 也只是命名约定，仍须在条件里写出低电平有效的行为。')
end()

start('10 寄存器、时钟与复位','实验二的先修模型')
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
p('posedge clk 指时钟上升沿；negedge rst_n 指复位下降沿。这是低电平有效的异步复位：rst_n 拉低即可清零，不必等待时钟。en=1 时才在时钟沿采样输入；en=0 时保持。')
table([
 ['复位方式','敏感列表','复位何时生效'],
 ['异步低有效','@(posedge clk or negedge rst_n)','rst_n 下降沿或复位有效时的时钟上升沿。'],
 ['同步低有效','@(posedge clk)','只在时钟上升沿检查 rst_n。'],
 ],[.22,.42,.36])
p('同步复位可把上例敏感列表改成仅 posedge clk，保留块内复位判断。复位选择应遵从实验任务；不要把 data_in、en 加入时序敏感列表。')
p('data_out <= data_out 明确表示保持；时序块中省略该保持分支也可表达保持，并不会因此产生锁存器。本指南为贴合课程 if/else 格式要求，示例显式写出。')
p('改成移位寄存器：将装入分支替换为 data_out <= {data_out[6:0], data_in[0]}，每个使能有效的时钟沿就左移一位，并把 data_in[0] 移入最低位。复位与保持分支不变。','small')
note('RTL 不用 initial 或声明时赋初值替代课程要求的复位。异步复位释放在真实系统中需要考虑同步处理；这是后续时序设计要点。')
end()

start('11 为什么时序逻辑用 <=','理解“本拍旧值、拍后新值”')
code('''// Place inside a module with clk, rst_n, data_in.
reg [7:0] stage_a;
reg [7:0] stage_b;
always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        stage_a <= 8'd0;
        stage_b <= 8'd0;
    end else begin
        stage_a <= data_in;
        stage_b <= stage_a;
    end
end''')
p('在一次触发中，非阻塞赋值先求右侧表达式，再安排左侧在相应更新阶段改变。因此 stage_b 读取的是本拍触发前的 stage_a；不是刚排定的新值。')
table([
 ['事件','沿前 data_in','沿后 stage_a','沿后 stage_b'],
 ['复位后','任意','0','0'],
 ['第 1 个上升沿','5','5','0'],
 ['第 2 个上升沿','9','9','5'],
 ['第 3 个上升沿','2','2','9'],
 ],[.28,.24,.24,.24])
h('阻塞赋值为什么不同？')
code('''// Do not use this to describe the two-stage register.
stage_a = data_in;
stage_b = stage_a;''')
p('在同一过程块里，= 立即更新左侧，下一条语句会看到更新后的值；这样 stage_b 可能读到同一拍的 data_in，破坏预期的两级流水关系。不同 always 块之间也可能出现仿真竞态。')
h('一条规则覆盖初学阶段的大部分情况')
p('组合 always 用 =，时序 always 用 <=；不要在同一个块中混用两者。<= 在 if (count <= 4\'d9) 内表示“小于等于”，在 count <= count + 1\'b1 中才表示非阻塞赋值。')
note('非阻塞赋值不表示多等一个时钟；它规定同一个仿真时刻内的更新顺序。寄存器的级数决定数据需要经过多少个时钟沿。')
end()

start('12 参数化模 N 计数器','实验三的先修模型')
code('''module counter_mod #(
    parameter WIDTH = 4,
    parameter [WIDTH-1:0] LAST = 9
)(
    input  wire             clk,
    input  wire             rst_n,
    input  wire             en,
    output reg  [WIDTH-1:0]  count
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            count <= {WIDTH{1'b0}};
        end else if (en == 1'b1) begin
            if (count == LAST) begin
                count <= {WIDTH{1'b0}};
            end else begin
                count <= count + 1'b1;
            end
        end else begin
            count <= count;
        end
    end
endmodule''','counter_mod.v')
p('默认 LAST=9，所以计数为 0、1、…、9、0，共 10 个状态。终值必须是 N-1；从 0 数到 N 则有 N+1 个状态，这是常见的差一错误。')
h('位宽与参数的关系')
p('WIDTH 位最多编码 2 的 WIDTH 次方个状态，因此 N≤2^WIDTH。模 10 至少要 4 位。N=1 时也至少保留 1 位声明，避免出现负下标或零位宽。上例参数要求 WIDTH≥1，LAST 必须能装进 WIDTH 位。')
h('如何验证')
p('先在仿真中把终值设为 3，观察 0→1→2→3→0；再暂停 en 验证保持，重新使能后继续计数；最后在计数中途复位。检查回零发生的准确时钟沿，而不只是看数值“在变化”。')
note('parameter 是 elaboration 时确定的结构常量，能在实例化时改值；它不是运行时可以修改的软件变量。固定内部常量用 localparam。')
end()

start('13 慢速动作与异步输入','计数、扫描与综合实验')
h('用时钟使能控制频率')
p('尽量让所有寄存器共享同一个主时钟。计数到终值时产生一个持续一拍的使能 tick；需要慢速动作的寄存器在 if (tick) 下更新。不要把普通组合逻辑输出或按钮直接当作时钟。')
code('''// Inside one module; PERIOD >= 1 and fits in CW bits.
localparam CW = 4;
localparam [CW-1:0] LAST = 4'd9;
reg [CW-1:0] div_count;
wire tick;
assign tick = (div_count == LAST);

always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        div_count <= {CW{1'b0}};
    end else if (tick == 1'b1) begin
        div_count <= {CW{1'b0}};
    end else begin
        div_count <= div_count + 1'b1;
    end
end''')
p('上例每 10 个时钟周期出现一次有效使能。若主时钟频率为 Fclk，目标使能频率为 Ftick，且能整除，则 PERIOD=Fclk/Ftick，终值为 PERIOD-1。真实主时钟频率应从板卡与约束确认。')
h('按键输入要经过哪些处理？')
flow(['外部按键','同步','消抖','单拍脉冲'])
p('同步：通常用同一时钟下的两级寄存器降低亚稳态传播概率。消抖：等待输入稳定一定时间，避免一次按下被识别为多次。单拍脉冲：对稳定按键值作边沿检测，例如 press = key_stable & ~key_last。')
p('两级同步不能消除机械抖动，也不适合直接保证多位数据同时采样一致。使用多位跨时钟数据时，需要握手等专门方法。')
note('以上是通用设计方法，不是已确定的实验六接口要求；正式实验如果指定分频或输入方案，应按任务完成。')
end()

start('14 数码管：先把一位数字点亮','实验四 · EGO1 特别说明')
p('EGO1 手册（指导书第 129-130 页）说明：段选和位选均为高电平有效。板上有两组 4 位数码管，各有一套段线与小数点线。不能直接照搬 Minisys 的低有效段码与位选。')
h('先明确向量与物理段的对应')
p('本例约定 seg[6:0]={g,f,e,d,c,b,a}，seg[0] 对应 a 段。点亮 0 需要 a、b、c、d、e、f 为 1，g 为 0，因此段码为 7\'b0111111。小数点 dp 单独控制。')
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
endmodule''','seg_decode.v')
p('本例只显示十进制 0-9，其他输入熄灭；需要十六进制 A-F 时再按字形补充 case。单个 4 位二进制值并不自动变成多位十进制数，比如 8\'d25 应先拆成十位 2 和个位 5。')
note('段码正确仍不代表接线正确。先固定一个位选、输出数字 8 检查所有段，再逐段点亮确认 a-g 的顺序。')
end()

start('15 四位动态扫描的写法','实验四 · 学习用完整模块')
code('''module scan4 (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        scan_tick,
    input  wire [15:0] digits,
    output wire [6:0]  seg,
    output reg  [3:0]  digit_en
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
            2'd0: begin
                digit_value = digits[3:0];
                digit_en = 4'b0001;
            end
            2'd1: begin
                digit_value = digits[7:4];
                digit_en = 4'b0010;
            end
            2'd2: begin
                digit_value = digits[11:8];
                digit_en = 4'b0100;
            end
            2'd3: begin
                digit_value = digits[15:12];
                digit_en = 4'b1000;
            end
            default: begin
                digit_value = 4'd0;
                digit_en = 4'b0000;
            end
        endcase
    end
    seg_decode u_seg_decode (.digit(digit_value), .seg(seg));
endmodule''','scan4.v',size=8.35)
p('digits 每 4 位已经是一个十进制数字编码，例如 16\'h1234。scan_tick 由计数器产生；每四次 tick 完成一轮扫描，所以单个位的刷新频率为 Ftick/4。此例控制一组四位，另一组应另行连接。','small',gap=5)
p('该模型用于理解语法；实际显示若出现重影，可增加“关位选→换段码→开位选”的消隐阶段。段线和位选的物理位序必须由 XDC 确认。','small')
end()

start('16 状态机先画图，再写代码','实验五 · 思维方法')
p('状态机就是“当前记忆状态 + 输入条件 → 下一状态与输出”。C 中常用 while 等待事件；同步硬件应该在每个时钟沿检查条件，并将等待过程表示成一个状态。')
h('学习模型：等待启动、运行、完成')
flow(['IDLE 等待','RUN 运行','DONE 完成'])
table([
 ['当前状态','条件','下一状态','输出 busy / done'],
 ['IDLE','start=0 / start=1','IDLE / RUN','0 / 0'],
 ['RUN','finish=0 / finish=1','RUN / DONE','1 / 0'],
 ['DONE','无条件','IDLE','0 / 1'],
 ],[.23,.27,.25,.25])
p('上表输出只取决于当前状态，是 Moore 型状态机。done 在 DONE 状态保持一个时钟周期，再自动回到 IDLE。Mealy 型输出还取决于当前输入，变化时机不同。')
h('按三部分拆开')
table([
 ['部分','写法','负责的事情'],
 ['状态寄存器','时钟 always，使用 <=','复位到 IDLE；每个时钟沿 state 更新为 next_state。'],
 ['状态转移','always @(*)，使用 =','读取 state 与输入，完整计算 next_state。'],
 ['输出译码','assign 或组合 always','把状态译成 busy、done 等输出。'],
 ],[.24,.33,.43])
p('这三部分在硬件里同时存在。组合转移先算出 next_state，下一时钟沿才把它存进 state。不要在转移逻辑中再给 state 赋值，否则破坏单一驱动关系。')
note('本例 start 和 finish 假定已在 clk 时钟域内稳定。若 start 来自按钮，应先经过同步、消抖和脉冲化；若长时间为 1，回到 IDLE 后可能再次启动。')
end()

start('17 状态机的规范模板','实验五 · 完整示例')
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
            IDLE: begin
                if (start == 1'b1) begin
                    next_state = RUN;
                end else begin
                    next_state = IDLE;
                end
            end
            RUN: begin
                if (finish == 1'b1) begin
                    next_state = DONE;
                end else begin
                    next_state = RUN;
                end
            end
            DONE: next_state = IDLE;
            default: next_state = IDLE;
        endcase
    end
    assign busy = (state == RUN);
    assign done = (state == DONE);
endmodule''','control_fsm.v',size=8.65)
p('localparam 表示模块内部固定状态编码。default 给未列出的状态一个恢复方向，但不能替代复位，也不能保证实际硬件中的所有故障都会自动恢复。仿真应检查复位、启动、等待、完成和重复启动。','small')
end()

start('18 模块实例化与综合实验拆分','连接硬件，而不是调用函数')
code('''module count_top (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       run_en,
    output wire [3:0] led
);
    wire [3:0] count_value;
    counter_mod #(
        .WIDTH (4),
        .LAST  (4'd9)
    ) u_counter_mod (
        .clk   (clk),
        .rst_n (rst_n),
        .en    (run_en),
        .count (count_value)
    );
    assign led = count_value;
endmodule''','count_top.v')
p('.count(count_value) 中，点号后面的 count 是子模块端口名，括号内的 count_value 是本层信号。模块名 counter_mod 必须与定义一致；实例名 u_counter_mod 用来区分这一份硬件。')
h('课程要求使用命名端口连接')
p('不要依靠位置连接，比如 counter_mod u0(clk,rst_n,en,q)。命名连接在接口调整后更容易发现错误。每个实例的输出用 wire 接收，端口宽度必须匹配，不要让两个输出同时驱动一条线。')
h('综合实验的通用拆分方式')
flow(['输入处理','控制状态机','数据寄存器','显示输出'])
p('先写接口表：方向、位宽、有效电平、更新时机。控制模块发出使能或清零请求；数据模块保存和运算；显示模块只解释显示数据。每个模块先单独仿真，再接成顶层。')
note('输入与控制可形成反馈连接，不必机械排成一条链。关键是明确谁拥有某个状态、谁驱动某条线，以及各模块共享的时钟与复位。')
end()

start('19 参数、数组与 for 循环','需要时再使用的语法')
h('向量与存储数组不同')
code('''reg [7:0] data_word;          // One 8-bit vector
reg [7:0] data_mem [0:7];     // Eight 8-bit elements
// data_mem[3] is one 8-bit element.
// data_mem[3][0] is bit 0 of element 3.''')
p('方括号在名字前定义每个元素的位宽，名字后定义元素个数。数组用于一组寄存器或存储描述；最终映射为寄存器还是存储资源取决于访问方式与综合工具，不是仅看声明。')
h('固定次数循环：描述重复的结构')
code('''// Fragment: reset an array; clk, rst_n already declared.
integer index;
always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        for (index = 0; index < 8; index = index + 1) begin
            data_mem[index] <= 8'd0;
        end
    end else begin
        // Teaching fragment: no write, retain all elements.
        for (index = 0; index < 8; index = index + 1) begin
            data_mem[index] <= data_mem[index];
        end
    end
end''')
p('这里在一次复位事件中清除全部元素，不是每拍清一个。index 是循环索引的必要用途之一；课程不建议无必要地用 integer 存储普通硬件数据。')
h('遵守本课程的循环约束')
p('按指导书第 40-41 页，RTL 循环上下界应可静态确定，优先使用各次迭代互不依赖的重复赋值，不用运行时输入决定次数。语言层面某些有依赖的固定循环也能综合，但本指南采用课程的保守写法。')
p('如果需求是“连续 8 个时钟，每拍处理一个元素”，应使用索引计数器和状态机，而不是期望一个 for 循环自动产生 8 拍延迟。实例重复连接可进一步学习 generate/genvar，暂不必用于实验一。')
note('RTL 不使用 wait、forever、repeat、while 来模拟软件等待。这些结构在 testbench 中可用于驱动与等待，两种文件用途应分开。')
end()

start('20 testbench：给电路输入，观察输出','实验一 · 与指导书保持一致')
code('''`timescale 1ns/1ps
module mux_sim ();
    wire       en;
    wire       mux_sel;
    wire [3:0] input_a;
    wire [3:0] input_b;
    wire [3:0] output_c;
    reg  [9:0] switch;
    assign {en, mux_sel, input_a, input_b} = switch;

    mux u_mux (
        .en       (en),
        .mux_sel  (mux_sel),
        .input_a  (input_a),
        .input_b  (input_b),
        .output_c (output_c)
    );
    initial begin
        switch = 10'b0_1_0010_0001;
        #5 switch = 10'b0_0_0010_0001;
        #5 switch = 10'b1_0_0001_0000;
        #5 switch = 10'b1_0_0001_0001;
        #5 switch = 10'b1_0_1000_0100;
        #5 switch = 10'b1_0_0100_0001;
        #5 switch = 10'b1_1_0001_0000;
        #5 switch = 10'b1_1_0001_0001;
        #5 switch = 10'b1_1_1000_0100;
        #5 switch = 10'b1_1_0100_0001;
        #10 $finish;
    end
endmodule''','mux_sim.v',size=8.9)
p('这是 Simulation Sources 中的 mux_sim.v；被测 mux.v 在 Design Sources 中。testbench 顶层没有外部端口。switch 在 initial 中赋值，所以是 reg；其余输入经 assign 拆分，所以是 wire。')
p('`timescale 的反引号不是单引号。1ns 是时间单位，1ps 是仿真精度，因此 #5 等待 5ns。第一组输入在 0ns 设置，后续每 5ns 改变，最后 55ns 结束。')
p('initial 从仿真开始执行一次；always 会持续响应事件。#、$finish、下面的 $display 等用于测试环境，不要放进需要综合上板的功能 RTL。')
note('指导书正文第 49 页使用 mux_sim.v，附录课件第 158 页提到 testbench.v；沿用正文和你现有工程的 mux_sim.v 命名。')
end()

start('21 让仿真自动判断结果','测试比“有波形”更进一步')
h('自动检查：完整的四组冒烟测试')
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
                $display("FAIL value=%b got=%h expect=%h",
                         value, result, expected);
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
endmodule''','mux_check.v',size=8.8)
p('task 把重复的测试动作封装起来；这里包含 #1，只用于 testbench。先等待组合逻辑稳定再检查。使用 !== 能把 x/z 当作失败，而 != 遇到未知值时可能返回 x，使 if 无法可靠报错。','small')
h('时序电路：错开驱动和采样时刻')
code('''// Testbench fragment with reg clk and reg rst_n.
initial clk = 1'b0;
always #5 clk = ~clk;   // 10ns period, simulation only
// Drive data/reset on a falling edge; check after rising edge.
// @(negedge clk); data_in = 8'd5;
// @(posedge clk); #1;  // Then compare registered output.''',size=8.4)
p('复位应在测试开始拉到有效，再避开采样沿释放。检查寄存器时等待非阻塞赋值更新，不要在同一上升沿立即采样旧输出。四组测试只验证基本功能，不等于完整覆盖。','small')
end()

start('22 读波形与定位故障','从证据判断代码')
h('实验一给定激励的预期输出')
table([
 ['时间 / ns','测试输入与模式','output_c'],
 ['0-10','en=0；5ns 改变 mux_sel','f（15），始终全 1'],
 ['10-15 / 15-20','加法 1+0 / 1+1','1 / 2'],
 ['20-25 / 25-30','加法 8+4 / 4+1','c（12）/ 5'],
 ['30-35 / 35-40','减法 1-0 / 1-1','1 / 0'],
 ['40-45 / 45-55','减法 8-4 / 4-1','4 / 3'],
 ],[.29,.45,.26])
h('先找异常的源头')
table([
 ['现象','优先检查'],
 ['输出是 x','寄存器是否复位？算术输入是否已有 x？是否存在多驱动？'],
 ['信号是 z','wire 是否无驱动？子模块输入是否漏接？顶层端口是否接对？'],
 ['始终为 0 或不更新','en 是否有效？复位是否一直有效？时钟是否在跳变？'],
 ['计数看起来很慢','仿真时长是否够？临时缩小测试参数，不改变设计的计数逻辑。'],
 ['仿真对，上板错','依次查顶层、器件、XDC 位序与极性、时钟约束和时序报告。'],
 ],[.3,.7])
p('在波形窗口同时看输入、输出和必要的内部状态，选择合适进制。先确认复位，再确认模式切换，最后核对关键时刻的具体数值。不要只凭绿色波形或“看起来有变化”判定通过。')
h('把观察写成有信息量的报告')
p('例如：“20ns 时 en=1、mux_sel=0、a=8、b=4，输出 c=12，与加法预期一致。”截图保留完整信号名，缩放到能看清变化的位置。RTL Analysis 与 Synthesis schematic 分别保存，不要把 Device 视图当作电路图。')
note('仿真验证模型行为；综合与实现检查能否映射到器件及满足时序；上板确认真实连接与外设。三者不能互相替代。')
end()

start('23 从 .v 文件到 EGO1 上板','Vivado 与 XDC')
flow(['设计与仿真','引脚约束','综合与实现','比特流与上板'])
table([
 ['文件 / 设置','负责什么'],
 ['设计 .v / Design Sources','可综合硬件模块。顶层选实际外部接口模块，例如 mux。'],
 ['仿真 .v / Simulation Sources','刺激输入和检查输出。仿真顶层选 mux_sim 或对应测试模块。'],
 ['pin.xdc / Constraints','顶层端口到物理引脚、I/O 电平标准及必要的时钟约束。'],
 ['.xpr','Vivado 工程描述；引用源文件，本身不是完整硬件设计。'],
 ['器件选择','你的红色 EGO1：xc7a35tcsg324-1。'],
 ],[.39,.61])
h('XDC 是约束语法，不是 Verilog')
code('''set_property PACKAGE_PIN T5 [get_ports {en}]
set_property IOSTANDARD LVCMOS33 [get_ports {en}]
set_property PACKAGE_PIN R1 [get_ports {input_a[0]}]
set_property IOSTANDARD LVCMOS33 [get_ports {input_a[0]}]''',size=8.7)
p('端口名必须与顶层定义完全一致。总线某位写 input_a[0]，用花括号包住以保护方括号。每个实际使用的端口都要分配正确引脚和 I/O 标准，不能只约束示例中的两根线。')
h('时序实验需要声明真实时钟')
code('''# Example only: use this period only for an actual 100MHz clock.
create_clock -name clk -period 10.000 [get_ports {clk}]''',size=8.3)
p('上面 10.000 的单位为 ns，对应 100MHz；它不会制造时钟。必须把 clk 绑定到板上的真实时钟输入，并采用实际频率。组合 mux 不需要因为模板存在就人为增加时钟。')
p('完成后检查综合警告、锁存器和多驱动，查看 RTL 与综合电路图，再运行实现并核对时序。实验一提交按指导书为 mux.v、pin.xdc 和报告 PDF；不要提交整个 Vivado 工程。')
note('VS Code 适合编辑；仿真器负责仿真，Vivado 负责目标器件的综合、实现与下载。编辑器插件本身不能代替这些工具。')
end()

start('24 课程规范：写完逐项核对','依据指导书第 38-41 页')
table([
 ['要求','具体写法 / 检查动作'],
 ['模块与文件','一个文件一个 module；模块名与文件名一致；小写英文。指定的 mux、mux_sim 等名称优先遵守。'],
 ['信号与常量','信号小写，多词用下划线；parameter/localparam/宏大写。常量注明位宽。'],
 ['语义命名','名字表达用途；低有效用 _n；时钟以 clk 开头；复位以 rst 开头。'],
 ['向量与接口','使用 [高位:0]；核对每一处运算、截取和端口连接的位宽。'],
 ['组合逻辑','always @(*)，阻塞赋值 =，完整 if/else 与 case/default；组合电路无需复位。'],
 ['时序逻辑','边沿触发、非阻塞赋值 <=；只有时钟和必要的异步复位出现在敏感列表。'],
 ['复位与初始化','RTL 不用 initial 初始化；有状态电路由复位进入确定状态。'],
 ['驱动归属','同一变量只在一个 always 赋值；一个块负责同类时序或组合行为的一组信号。'],
 ['同步设计','统一时钟边沿；不在敏感列表放表达式；除异步复位外不混用上升沿和下降沿。'],
 ['例化与参数','使用 .端口名(信号)；实例名 u_模块名 或 模块名_inst；可配置参数放端口列表前。'],
 ['结构与循环','不用功能 RTL 中的 wait/forever/repeat/while；for 采用常量边界；避免无必要的 integer。'],
 ['完整性','尽量不留悬空端口；各块能说明硬件含义；读懂并处理重要警告。'],
 ],[.22,.78])
p('排版建议：每级缩进 4 个空格、端口一行一个、运算符两侧留空格、相关声明对齐、注释说明意图。这里的“4 空格”是本指南的统一习惯，指导书未规定固定缩进宽度。','small')
end()

start('25 六项实验的练习清单','先独立完成，再核对答案')
table([
 ['阶段','练习与验证目标'],
 ['组合电路','① 写 mux 的三行功能表；用 5+3、5-3、en=0 验证。② 解释 4 位输出下 15+1 和 3-5 的位模式。'],
 ['寄存器','③ 复位后 en=0，输入连续变化，输出应怎样？④ 给第 12 页两级寄存器连续输入 6、7、8，画每拍输出。'],
 ['计数器','⑤ 设计模 6 计数器，求最小位宽与终值；测试回零、暂停和复位。'],
 ['数码管','⑥ 用本指南的段序写数字 1 与 8 的段码；说明四位扫描每一步点亮哪个位。'],
 ['状态机','⑦ 给第 18 页的状态机产生一次 start、稍后产生 finish，推算 busy 与 done 的时刻。'],
 ['综合实验准备','⑧ 把计数、数码管译码和扫描连接起来，列出内部信号方向、位宽和唯一驱动者。'],
 ],[.22,.78])
h('每次都做一次故意“破坏”')
p('组合电路故意删掉 else，观察工具是否提示锁存器；寄存器故意不复位，观察 x；测试模块故意漏接一个输入，观察 z；计数器把终值改大 1，观察回零时刻。随后恢复正确代码，比较证据。')
h('覆盖什么才算认真测试？')
p('组合电路：所有模式、典型值、0 与最大值。寄存器：复位、装入、保持、再次装入。计数器：终值前一拍、终值、回零、暂停。扫描：所有位选及段码。状态机：所有状态、每条转移以及等待条件不满足的情况。')
p('mux 总共只有 2×2×16×16=1024 组二态输入，熟悉 testbench 的 for 后可以穷举。期望值要根据需求计算，不能只是复制被测代码的同一个错误。')
note('学习目标是能解释并修改代码。先预测结果，再跑仿真；预测与波形不一致时，优先找出是哪条语义理解错了。')
end()

start('26 练习答案与关键判断','检查自己的硬件思维')
table([
 ['题号','答案与理由'],
 ['①','en=0：1111；en=1 且 sel=0：a+b；en=1 且 sel=1：a-b。5+3 输出 1000，5-3 输出 0010。'],
 ['②','15+1 的低 4 位为 0000；3-5 的低 4 位为 1110。实验一均按 4 位无符号输出观察。'],
 ['③','复位后输出为 0；en=0 时，即使 data_in 变化也保持 0。en=1 时仅在有效时钟沿采样。'],
 ['④','复位后 (a,b)=(0,0)；三拍之后依次为 (6,0)、(7,6)、(8,7)。b 比 a 晚一级寄存器。'],
 ['⑤','3 位足够编码 0-5，终值为 3\'d5。不能把终值写成 6；那会产生 7 个计数状态。'],
 ['⑥','段序 {g,f,e,d,c,b,a}：1 为 0000110，8 为 1111111。四位高有效位选依次为 0001、0010、0100、1000。'],
 ['⑦','在 IDLE 中的采样沿看到 start=1 后进入 RUN，busy=1；RUN 中看到 finish=1 后进入 DONE，done=1；再过一沿回 IDLE。'],
 ['⑧','计数值由计数器驱动；扫描索引由扫描寄存器驱动；段码由译码器驱动。连接用 wire，时钟复位一致，不能让显示模块再修改计数值。'],
 ],[.1,.9])
h('四个常见的判断题')
p('“reg 就是寄存器”是错的，存储是否产生取决于赋值过程。“组合逻辑漏赋值会自动清零”是错的，可能推断锁存器。“<= 会晚一个时钟”不准确，它首先是同一时刻的仿真更新规则。“写了 #5 上板也会等 5ns”是错的，硬件等待要由时钟结构实现。')
h('遇到暂时不懂的部分')
p('先让自己能口述一段代码的输入、条件、输出和更新时间。暂时不会参数化、数组或 task，并不妨碍先完成一个规范的 mux、寄存器或计数器。再逐步把重复结构封装起来。')
end()

start('27 一页速查：写代码时放在旁边','核心模板与语法')
code('''// Combinational logic: output declared reg.
always @(*) begin
    if (sel == 1'b1) begin
        result = data_a;
    end else begin
        result = data_b;
    end
end

// Sequential logic: q declared reg.
always @(posedge clk or negedge rst_n) begin
    if (rst_n == 1'b0) begin
        q <= 8'd0;
    end else begin
        q <= d;
    end
end

// Continuous connection: result declared wire instead.
// assign result = sel ? data_a : data_b;
// Use one implementation, not both on the same signal.''',size=9)
table([
 ['需要表达','使用'],
 ['4 位值 / 位选 / 部分位选',"4'd5；bus[0]；bus[7:4]"],
 ['拼接 / 重复',"{high, low}；{8{1'b0}}"],
 ['多个互斥选择','case (信号) ... default: ... endcase'],
 ['创建模块实例','模块名 u_模块名 (.端口名(本层信号), ...);'],
 ['可覆盖 / 内部固定参数','parameter / localparam'],
 ['组合关系 / 时序状态更新','= / <='],
 ['仅测试环境','initial、#延时、$display、$finish、task 测试动作'],
 ],[.42,.58])
note('写完先核对五项：位宽、极性、所有分支、唯一驱动、时钟与复位。再仿真，不要直接跳到生成比特流。')
end()

start('28 资料定位与后续学习','依据、范围与阅读方式')
p('本指南根据你提供的《数字逻辑设计-完整交互指导书.pdf》整理。下面页码是该合并 PDF 的连续页序；其中 EGO1 手册还保留了原手册自己的页码。')
table([
 ['来源位置','本指南如何使用'],
 ['第 38-41 页：Verilog代码规范','作为模块、命名、赋值、复位、实例化、循环等课程规范的依据。'],
 ['第 47-50 页：实验内容与提交要求','作为译码器、mux 功能、接口、激励与实验一提交格式的依据。'],
 ['第 51 页：仿真分析示例','作为“结合关键输入输出变化说明波形”的方法依据。'],
 ['第 75-89 页：仿真与报错排查','用于补充 x/z、连接、位宽、多驱动、仿真和综合差异的调试思路。'],
 ['第 128-130 页：EGO1 开关、LED、数码管','核对红色板卡的输入输出资源、段选位选极性和两组段线。'],
 ['第 145 页：本学期实验安排','六项实验名称、学时和分值的来源；据此组织后续先修内容。'],
 ],[.43,.57])
h('哪些是课程要求，哪些是学习补充？')
p('第 25 页明确汇总课程规则。寄存器、模 N 计数器、四位扫描和三状态控制器是为后续实验准备的教学模型；实际项目名称、接口、复位形式、扫描位数和综合实验功能，应与老师后续详细要求对齐。')
h('关于示例代码的使用')
p('完整示例按 Verilog-2001 编写，已核对接口、赋值方式和教学用例的预期值。本次未在 Vivado 中实际编译、综合或上板；使用前请在自己的环境运行仿真。片段不是独立文件，需结合上下文声明信号。')
p('建议按“预测→编写→仿真→解释→上板”循环学习。拿到新实验时先读功能表与时序图，再查本指南对应章节；不需要为了开始实验一就先掌握所有高级语法。')
note('资料日期：2026-10-17。此文是个人学习指南；正式报告仍应依据你自己的运行结果、波形和上板观察完成。')
end()

assert n==29
c.save()
(SRC/'指南正文.md').write_text('\n'.join(alltext),encoding='utf-8')
(SRC/'目录.json').write_text(json.dumps(contents,ensure_ascii=False,indent=2),encoding='utf-8')
r=PdfReader(OUT)
assert len(r.pages)==29
for i,page in enumerate(r.pages):
 text=page.extract_text()
 assert len(text)>100,(i,'missing text')
assert '基础语法与实验实践' in r.pages[0].extract_text()
print(OUT)
print('Pages:',len(r.pages),'Bytes:',OUT.stat().st_size)
