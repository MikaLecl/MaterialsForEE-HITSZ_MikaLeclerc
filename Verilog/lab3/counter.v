`timescale 1ns/1ps

module counter #(
    parameter CNT_FAST = 25'd199_999,
    parameter CNT_SLOW = 25'd9_999_999
) (
    input  wire        clk,
    input  wire        rst,
    input  wire        freq_ctrl,//1->500Hz,0->10Hz
    output reg  [24:0] cnt,
    output wire        cnt_end
);

    wire [24:0] cnt_max;

    assign cnt_max = freq_ctrl ? CNT_FAST : CNT_SLOW;
    assign cnt_end = (cnt >= cnt_max);

    always @(posedge clk or posedge rst) begin
        if (rst)
            cnt <= 25'd0;
        else if (cnt_end)
            cnt <= 25'd0;
        else
            cnt <= cnt + 1'b1;
    end

endmodule
