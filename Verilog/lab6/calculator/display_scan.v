`timescale 1ns/1ps
module display_scan #(parameter SCAN_MAX=99999)(
    input wire clk, 
    input wire rst, 
    input wire [31:0] digits,
    input wire [7:0] show, 
    input wire [7:0] minus,//这个是两个实验重复用的，有一个多余功能
    output wire [7:0] led_en, 
    output wire [7:0] led_cx, 
    output wire [7:0] led_cx1
);
reg [16:0] cnt;
reg [2:0] index;
reg [7:0] seg;
wire [3:0] digit = digits >> (index*4);
always @(posedge clk or posedge rst) begin
    if (rst) 
        cnt<=17'd0;
    else if (cnt==SCAN_MAX) 
        cnt<=17'd0;
    else 
        cnt<=cnt+1'b1;
end //1ms
always @(posedge clk or posedge rst) begin
    if (rst) 
        index<=3'd0;
    else if (cnt==SCAN_MAX) 
        index<=index+1'b1;
end //轮流选中八位数码管
always @(*) begin
    if (minus[index]) 
        seg=8'h02;
    else begin
        case (digit)
            4'h0: seg=8'hFC; 
            4'h1: seg=8'h60;
            4'h2: seg=8'hDA; 
            4'h3: seg=8'hF2;
            4'h4: seg=8'h66; 
            4'h5: seg=8'hB6;
            4'h6: seg=8'hBE; 
            4'h7: seg=8'hE0;
            4'h8: seg=8'hFE; 
            4'h9: seg=8'hF6;
            4'hA: seg=8'hEE; 
            4'hB: seg=8'h3E;
            4'hC: seg=8'h9C; 
            4'hD: seg=8'h7A;
            4'hE: seg=8'h9E; 
            4'hF: seg=8'h8E;
            default: seg=8'h00;
        endcase
    end
end
assign led_en = show[index] ? (8'b1 << index) : 8'd0;
assign led_cx = (!index[2] && show[index]) ? seg : 8'd0;
assign led_cx1 = (index[2] && show[index]) ? seg : 8'd0;
endmodule
