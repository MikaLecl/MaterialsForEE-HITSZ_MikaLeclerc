`timescale 1ns/1ps

module key_debounce #(
    parameter CNT_MAX = 21'd1999999//20ms
) (
    input  wire clk,
    input  wire rst,
    input  wire key_in,
    output reg  key_out
);

    reg key_r0;
    reg key_r1;
    reg [20:0] cnt;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            key_r0 <= 1'b0;
            key_r1 <= 1'b0;
        end
        else begin
            key_r0 <= key_in;
            key_r1 <= key_r0;
        end
    end

    always @(posedge clk or posedge rst) begin
        if (rst)
            cnt <= 21'd0;
        else if (key_r1 == key_out || cnt == CNT_MAX)
            cnt <= 21'd0;
        else
            cnt <= cnt + 1'b1;
    end

    always @(posedge clk or posedge rst) begin
        if (rst)
            key_out <= 1'b0;
        else if (key_r1 != key_out && cnt == CNT_MAX)
            key_out <= key_r1;
    end

endmodule
