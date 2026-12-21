`timescale 1ns/1ps
module top #(parameter BIT_CYCLES=10416, parameter SCAN_MAX=99999)(
    input wire clk,
    input wire rst,
    input wire uart_rx,
    output wire uart_tx,
    output wire [7:0] led_en,
    output wire [7:0] led_cx,
    output wire [7:0] led_cx1
);
wire rx_valid,tx_valid;
wire [7:0] rx_data,tx_data,show;
wire [31:0] digits;
wire result_valid;
wire signed [14:0] result;
wire [7:0] minus;

uart_recv #(.BIT_CYCLES(BIT_CYCLES)) u_recv (
    .clk(clk),.rst(rst),.din(uart_rx),.valid(rx_valid),.data(rx_data)
); //接收串口字节
uart_send #(.BIT_CYCLES(BIT_CYCLES)) u_send (
    .clk(clk),.rst(rst),.valid(tx_valid),.data(tx_data),.dout(uart_tx)
); //发送串口字节
calc_parser u_parser (
    .clk(clk),.rst(rst),.valid(rx_valid),.data(rx_data),
    .result_valid(result_valid),.result(result)
); //解析算式并计算
calc_control #(.BIT_CYCLES(BIT_CYCLES)) u_control (
    .clk(clk),.rst(rst),.result_valid(result_valid),.result(result),
    .tx_valid(tx_valid),.tx_data(tx_data),.digits(digits),.show(show),.minus(minus)
); //回复并显示结果
display_scan #(.SCAN_MAX(SCAN_MAX)) u_display (
    .clk(clk),.rst(rst),.digits(digits),.show(show),.minus(minus),
    .led_en(led_en),.led_cx(led_cx),.led_cx1(led_cx1)
); //扫描数码管
endmodule
