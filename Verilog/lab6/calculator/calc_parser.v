`timescale 1ns/1ps
module calc_parser (
    input wire clk, 
    input wire rst, 
    input wire valid, 
    input wire [7:0] data,
    output reg result_valid, 
    output reg signed [14:0] result
);
localparam FIRST=2'd0, SECOND=2'd1, CALC=2'd2;
reg [1:0] current_state,next_state;
reg [6:0] a,b;
reg [7:0] op;
reg have_a,have_b;
wire number=(data>="0" && data<="9");
wire operator=(data=="+" || data=="-" || data=="*" || data=="/");
wire [7:0] digit=data-8'h30;//ASCII码转为数字
wire line_end=valid && (data==8'h0D || data==8'h0A);
wire incomplete_end=valid && data=="=" && (current_state!=SECOND || !have_b);
localparam [20:0] IDLE_MAX=21'd1999999;
reg [20:0] idle_cnt;
wire idle_end=have_a && !valid && idle_cnt==IDLE_MAX;
wire clear_input=line_end || incomplete_end || idle_end;

always @(posedge clk or posedge rst) begin
    if (rst)
        idle_cnt<=0;
    else if (valid || !have_a || idle_end)
        idle_cnt<=0;
    else
        idle_cnt<=idle_cnt+1'b1;
end //字符间隔达到20ms，清除未完成的算式
always @(posedge clk or posedge rst) begin
    if (rst) 
        current_state<=FIRST;
    else 
        current_state<=next_state;
end //更新解析状态
always @(*) begin
    next_state=current_state;
    if (clear_input) next_state=FIRST;
    else case (current_state)
        FIRST: if (valid && operator && have_a) 
                    next_state=SECOND;
        SECOND: if (valid && data=="=" && have_b) 
                    next_state=CALC;
        CALC: next_state=FIRST;
        default:next_state=FIRST;
    endcase
end //识别操作符和等号
always @(posedge clk or posedge rst) begin
    if (rst) 
        a<=0;
    else if (current_state==CALC || clear_input)
        a<=0;
    else if (current_state==FIRST && valid && number) 
        a<=a*7'd10+digit[6:0];
end //拼接第一个十进制数
always @(posedge clk or posedge rst) begin
    if (rst) b<=0;
    else if (current_state==CALC || clear_input)
        b<=0;
    else if (current_state==SECOND && valid && number) 
        b<=b*7'd10+digit[6:0];
end //拼接第二个十进制数
always @(posedge clk or posedge rst) begin
    if (rst) begin 
        have_a<=0; 
        have_b<=0; 
    end
    else if (current_state==CALC || clear_input) begin
        have_a<=0; 
        have_b<=0; 
    end
    else if (valid && number) begin
        if (current_state==FIRST) 
            have_a<=1;
        if (current_state==SECOND) 
            have_b<=1;
    end
end //记录操作数是否有效
always @(posedge clk or posedge rst) begin
    if (rst) 
        op<=0;
    else if (current_state==FIRST && valid && operator && have_a) 
        op<=data;
end //保存运算符
always @(posedge clk or posedge rst) begin
    if (rst) 
        result<=0;
    else if (current_state==CALC) begin
        case (op)
            "+":result<=$signed({8'd0,a})+$signed({8'd0,b});
            "-":result<=$signed({8'd0,a})-$signed({8'd0,b});
            "*":result<={8'd0,a}*{8'd0,b};
            "/":result<=b==0 ? 15'd0 : {8'd0,a}/{8'd0,b};
            default:result<=0;
        endcase
    end
end //计算结果，除法保留整数部分
always @(posedge clk or posedge rst) begin
    if (rst) result_valid<=0;
    else result_valid<=(current_state==CALC);
end //通知结果已更新
endmodule
