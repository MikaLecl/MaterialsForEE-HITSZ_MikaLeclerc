`timescale 1ns/1ps
module top #(parameter BIT_CYCLES=10416, parameter SCAN_MAX=99999, parameter KEY_MAX=1999999, parameter [15:0] GROUP="18")(
    input wire clk,
    input wire rst,
    input wire uart_rx,
    input wire key_send,
    output wire uart_tx,
    output wire [7:0] led_en,
    output wire [7:0] led_cx,
    output wire [7:0] led_cx1
);
wire rx_valid,tx_valid;
wire [7:0] rx_data,tx_data,show;
wire [31:0] digits;
wire key_pulse;

uart_recv #(.BIT_CYCLES(BIT_CYCLES)) u_recv (
    .clk(clk),.rst(rst),.din(uart_rx),.valid(rx_valid),.data(rx_data)
); //接收串口字节
uart_send #(.BIT_CYCLES(BIT_CYCLES)) u_send (
    .clk(clk),.rst(rst),.valid(tx_valid),.data(tx_data),.dout(uart_tx)
); //发送串口字节
key_filter #(.KEY_MAX(KEY_MAX)) u_key (
    .clk(clk),.rst(rst),.key_in(key_send),.key_pulse(key_pulse)
); //消抖并检测按下
basic_control #(.BIT_CYCLES(BIT_CYCLES)) u_control (
    .clk(clk),.rst(rst),.key_pulse(key_pulse),.rx_valid(rx_valid),.rx_data(rx_data),
    .tx_valid(tx_valid),.tx_data(tx_data),.digits(digits),.show(show)
); //处理显示内容和个人信息
display_scan #(.SCAN_MAX(SCAN_MAX)) u_display (
    .clk(clk),.rst(rst),.digits(digits),.show(show),.minus(8'd0),
    .led_en(led_en),.led_cx(led_cx),.led_cx1(led_cx1)
); //扫描数码管
endmodule
