`timescale 1ns / 1ps

module counter #(
    parameter WIDTH = 25
)(
    input wire clk,
    input wire rst,
    input wire en,
    input wire [WIDTH-1:0] cnt_max,
    output reg [WIDTH-1:0] cnt,
    output wire cnt_end
);

assign cnt_end = en && (cnt == cnt_max);

always @(posedge clk or posedge rst) begin
    if (rst)
        cnt <= 0;
    else if (!en || cnt_end)
        cnt <= 0;
    else
        cnt <= cnt + 1'b1;
end

endmodule
