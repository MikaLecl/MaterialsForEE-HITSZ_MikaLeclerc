`timescale 1ns/1ps
module key_filter #(parameter KEY_MAX=1999999)(
    input wire clk, 
    input wire rst, 
    input wire key_in, 
    output wire key_pulse
);
reg key_r0,key_r1,key_clean,key_last;
reg [20:0] cnt;
always @(posedge clk or posedge rst) begin
    if (rst) begin 
        key_r0<=0; 
        key_r1<=0; 
    end
    else begin 
        key_r0<=key_in; 
        key_r1<=key_r0; 
    end
end
always @(posedge clk or posedge rst) begin
    if (rst) 
        cnt<=0;
    else if (key_r1==key_clean || cnt==KEY_MAX) 
        cnt<=0;
    else 
        cnt<=cnt+1'b1;
end //等待20ms
always @(posedge clk or posedge rst) begin
    if (rst) 
        key_clean<=0;
    else if (cnt==KEY_MAX) 
        key_clean<=key_r1;
end //消抖后的电平进入key_clean
always @(posedge clk or posedge rst) begin
    if (rst) 
        key_last<=0;
    else 
        key_last<=key_clean;
end //上一周期电平进入key_last
assign key_pulse=key_clean && !key_last;
endmodule
