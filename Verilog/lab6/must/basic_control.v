`timescale 1ns/1ps
module basic_control #(parameter BIT_CYCLES=10416)(
    input wire clk, 
    input wire rst, 
    input wire key_pulse,
    input wire rx_valid, 
    input wire [7:0] rx_data,
    output wire tx_valid, 
    output reg [7:0] tx_data,
    output wire [31:0] digits, 
    output wire [7:0] show
);
localparam SLOT=10*BIT_CYCLES+16;
reg [23:0] history;
reg [2:0] used;
reg [7:0] sent;
reg active;
reg [16:0] timer;
reg [3:0] index;
reg [7:0] pending;
wire finish_char = active && timer==SLOT-1;
wire start_message = !active && pending!=0;
wire is_hex = (rx_data>="0" && rx_data<="9") || (rx_data>="A" && rx_data<="F");
wire [7:0] hex_value = rx_data<="9" ? rx_data-8'h30 : rx_data-8'h37;
assign tx_valid=active && timer==0;
assign digits={sent,history};
assign show=8'hC0 | ((8'b1 << used)-1'b1);
always @(posedge clk or posedge rst) begin
    if (rst) 
        history<=0;
    else if (rx_valid && is_hex) 
        history<={history[19:0],hex_value[3:0]};
end //保存最近六个字符
always @(posedge clk or posedge rst) begin
    if (rst) 
        used<=0;
    else if (rx_valid && is_hex && used<6) 
        used<=used+1'b1;
end //高位未收到字符时熄灭
always @(posedge clk or posedge rst) begin
    if (rst) 
        pending<=0;
    else case ({key_pulse,start_message})
        2'b10: if (pending!=8'hFF) 
            pending<=pending+1'b1;
        2'b01: pending<=pending-1'b1;
        default: pending<=pending;
    endcase
end //发送时再按S2进行记录
always @(posedge clk or posedge rst) begin
    if (rst) 
        active<=0;
    else if (start_message) 
        active<=1;
    else if (finish_char && index==12) 
        active<=0;
end //一次按键发送一组信息
always @(posedge clk or posedge rst) begin
    if (rst) 
        timer<=0;
    else if (!active || finish_char) 
        timer<=0;
    else 
        timer<=timer+1'b1;
end //留出完整数据帧时间
always @(posedge clk or posedge rst) begin
    if (rst) 
        index<=0;
    else if (!active) 
        index<=0;
    else if (finish_char) 
        index<=index+1'b1;
end //选择待发送字符
always @(posedge clk or posedge rst) begin
    if (rst) 
        sent<=0;
    else if (finish_char) begin
        if (sent==8'h99) 
            sent<=0;
        else if (sent[3:0]==9) 
            sent<={sent[7:4]+4'd1,4'd0};
        else 
            sent<=sent+1'b1;
    end
end //累计已发送字符，十进制00到99
always @(*) begin
    case (index)
        0:tx_data="1"; 
        1:tx_data="8"; 
        2:tx_data="+";
        3:tx_data="2"; 
        4:tx_data="0"; 
        5:tx_data="2"; 
        6:tx_data="5";
        7:tx_data="3"; 
        8:tx_data="1"; 
        9:tx_data="0"; 
        10:tx_data="5";
        11:tx_data="9"; 
        12:tx_data="8"; 
        default:tx_data=8'h20;
    endcase
end
endmodule
