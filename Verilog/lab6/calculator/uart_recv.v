`timescale 1ns/1ps
module uart_recv #(parameter BIT_CYCLES = 10416)(
    input wire clk, 
    input wire rst, 
    input wire din,
    output reg valid, 
    output reg [7:0] data
);
localparam IDLE  = 2'b00;
localparam START = 2'b01;
localparam DATA  = 2'b10;
localparam STOP  = 2'b11;
reg [1:0] current_state, next_state;
reg din_r0, din_r1;
reg [13:0] cnt;
reg [2:0] bit_index;
reg [7:0] data_reg;
wire cnt_end = (cnt == BIT_CYCLES-1);
wire cnt_half = (cnt == BIT_CYCLES/2-1);

always @(posedge clk or posedge rst) begin
    if (rst) begin 
        din_r0<=1'b1; 
        din_r1<=1'b1; 
    end
    else begin 
        din_r0<=din; 
        din_r1<=din_r0; 
    end
end //同步串口输入

always @(posedge clk or posedge rst) begin
    if (rst) 
        current_state<=IDLE;
    else 
        current_state<=next_state;
end //现态

always @(*) begin
    next_state=current_state;
    case (current_state)
        IDLE: if (!din_r1) 
                next_state=START;
        START: begin
            if (cnt_half && din_r1) 
                next_state=IDLE;
            else if (cnt_end)  
                next_state=DATA;
            end
        DATA: if (cnt_end && bit_index==3'd7) 
                next_state=STOP;
        STOP: if (cnt_end) 
                next_state=IDLE;
        default: next_state=IDLE;
    endcase
end //判断次态

always @(posedge clk or posedge rst) begin
    if (rst) 
        cnt<=14'd0;
    else if (current_state==IDLE || cnt_end) 
        cnt<=14'd0;
    else 
        cnt<=cnt+1'b1;
end //产生每一位中点和结束时刻

always @(posedge clk or posedge rst) begin
    if (rst) 
        bit_index<=3'd0;
    else if (current_state!=DATA) 
        bit_index<=3'd0;
    else if (cnt_end) 
        bit_index<=bit_index+1'b1;
end

always @(posedge clk or posedge rst) begin
    if (rst)
        data_reg<=8'd0;
    else if (current_state==DATA && cnt_half)
        data_reg[bit_index]<=din_r1;
end //在数据位中点采样

always @(posedge clk or posedge rst) begin
    if (rst) 
        data<=8'd0;
    else if (current_state==STOP && cnt_half && din_r1) 
        data<=data_reg;
end //输出完整字节

always @(posedge clk or posedge rst) begin
    if (rst) 
        valid<=1'b0;
    else 
        valid<=(current_state==STOP && cnt_half && din_r1);
end //有效信号保持一个周期
endmodule
