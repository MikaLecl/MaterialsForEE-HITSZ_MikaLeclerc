`timescale 1ns/1ps
module calc_control #(parameter BIT_CYCLES=10416)(
    input wire clk,
    input wire rst,
    input wire result_valid,
    input wire signed [14:0] result,
    output wire tx_valid,
    output reg [7:0] tx_data,
    output wire [31:0] digits,
    output wire [7:0] show,
    output wire [7:0] minus
);
localparam SLOT=10*BIT_CYCLES+16;
reg signed [14:0] queue [0:15];
reg [3:0] wr_ptr,rd_ptr;
reg [4:0] count;
reg signed [14:0] sending,display_value;
reg active;
reg [16:0] timer;
reg [2:0] index;
reg [14:0] remain;
reg [3:0] thousands,hundreds,tens;
wire pop=!active && count!=0;
wire push=result_valid && (count<16 || pop);
wire finish_char=active && timer==SLOT-1;
wire [14:0] magnitude=display_value[14] ? -display_value : display_value;
wire [14:0] send_abs=sending[14] ? -sending : sending;
wire [3:0] d0=magnitude%10,d1=(magnitude/10)%10,d2=(magnitude/100)%10,d3=(magnitude/1000)%10;
assign digits={16'd0,d3,d2,d1,d0};
assign show=display_value[14] ? 8'h1F : 8'h0F;
assign minus=display_value[14] ? 8'h10 : 8'h00;
assign tx_valid=active && timer==0;
always @(posedge clk) begin
    if (push) 
        queue[wr_ptr]<=result;
end //缓存连续计算的结果
always @(posedge clk or posedge rst) begin
    if (rst) 
        wr_ptr<=0;
    else if (push) 
        wr_ptr<=wr_ptr+1'b1;
end //更新写入位置
always @(posedge clk or posedge rst) begin
    if (rst) 
        rd_ptr<=0;
    else if (pop) 
        rd_ptr<=rd_ptr+1'b1;
end //更新读取位置
always @(posedge clk or posedge rst) begin
    if (rst) 
        count<=0;
    else 
        case ({push,pop})
            2'b10:count<=count+1'b1;
            2'b01:count<=count-1'b1;
            default:count<=count;
    endcase
end //记录待回复结果个数
always @(posedge clk or posedge rst) begin
    if (rst) 
        sending<=0;
    else if (pop) 
        sending<=queue[rd_ptr];
end //发送期间保持结果不变
always @(posedge clk or posedge rst) begin
    if (rst) 
        display_value<=0;
    else if (result_valid) 
        display_value<=result;
end //数码管显示最新结果
always @(posedge clk or posedge rst) begin
    if (rst) 
        active<=0;
    else if (pop) 
        active<=1;
    else if (finish_char && index==5) 
        active<=0;
end //每次回复符号、四位数字和换行
always @(posedge clk or posedge rst) begin
    if (rst) 
        timer<=0;
    else if (!active || finish_char) 
        timer<=0;
    else 
        timer<=timer+1'b1;
end //控制字符发送间隔
always @(posedge clk or posedge rst) begin
    if (rst) 
        index<=0;
    else if (!active) 
        index<=0;
    else if (finish_char) 
        index<=index+1'b1;
end //选择回复字符
always @(posedge clk or posedge rst) begin
    if (rst) begin
        remain<=15'd0;
        thousands<=4'd0;
        hundreds<=4'd0;
        tens<=4'd0;
    end
    else if (tx_valid && index==3'd0) begin
        remain<=send_abs;
        thousands<=4'd0;
        hundreds<=4'd0;
        tens<=4'd0;
    end
    else if (active && index==3'd0) begin
        if (remain>=15'd1000) begin
            remain<=remain-15'd1000;
            thousands<=thousands+1'b1;
        end
        else if (remain>=15'd100) begin
            remain<=remain-15'd100;
            hundreds<=hundreds+1'b1;
        end
        else if (remain>=15'd10) begin
            remain<=remain-15'd10;
            tens<=tens+1'b1;
        end
    end
end //发送符号时拆出十进制各位
always @(*) begin
    case (index)
        0:tx_data=sending[14] ? "-" : "+";
        1:tx_data={4'h3,thousands};
        2:tx_data={4'h3,hundreds};
        3:tx_data={4'h3,tens};
        4:tx_data={4'h3,remain[3:0]};
        5:tx_data=8'h0A;
        default:tx_data=8'h20;
    endcase
end //转换为ASCII字符
endmodule
