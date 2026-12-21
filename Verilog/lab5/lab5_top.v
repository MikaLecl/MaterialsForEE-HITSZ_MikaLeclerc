`timescale 1ns / 1ps

module lab5_top (
    input wire clk,
    input wire rst,
    output wire uart_tx
);

reg [3:0] char_index;
reg [7:0] data;
wire valid;
wire [24:0] send_cnt;
wire [24:0] send_max;
wire send_end;

assign send_max = (char_index == 4'd14) ? 25'd25109999 : 25'd109999;
assign valid = !rst && (send_cnt == 25'd0);

counter #(.WIDTH(25)) u_send_counter (
    .clk(clk),
    .rst(rst),
    .en(1'b1),
    .cnt_max(send_max),
    .cnt(send_cnt),
    .cnt_end(send_end)
);

uart_send u_uart_send (
    .clk(clk),
    .rst(rst),
    .valid(valid),
    .data(data),
    .dout(uart_tx)
);

always @(posedge clk or posedge rst) begin
    if (rst)
        char_index <= 4'd0;
    else if (send_end) begin
        if (char_index == 4'd14)
            char_index <= 4'd0;
        else
            char_index <= char_index + 1'b1;
    end
end //依次发送字符，发完学号后从头开始

always @(*) begin
    case (char_index)
        4'd0: data = "h";
        4'd1: data = "i";
        4'd2: data = "t";
        4'd3: data = "s";
        4'd4: data = "z";
        4'd5: data = "2";
        4'd6: data = "0";
        4'd7: data = "2";
        4'd8: data = "5";
        4'd9: data = "3";
        4'd10: data = "1";
        4'd11: data = "0";
        4'd12: data = "5";
        4'd13: data = "9";
        4'd14: data = "8";
        default: data = "h";
    endcase
end //将字符转换为ASCII编码

endmodule
