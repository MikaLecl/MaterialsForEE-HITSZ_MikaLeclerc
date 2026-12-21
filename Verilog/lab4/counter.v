`timescale 1ns/1ps

module counter #(
    parameter CNT_MAX = 25'd9999999
) (
    input  wire        clk,
    input  wire        rst,
    input  wire        en,//0暂停，1计数
    output reg  [24:0] cnt,
    output wire        cnt_end
);

    assign cnt_end = en && (cnt == CNT_MAX);

    always @(posedge clk or posedge rst) begin
        if (rst)
            cnt <= 25'd0;
        else if (en) begin
            if (cnt_end)
                cnt <= 25'd0;
            else
                cnt <= cnt + 1'b1;
        end
    end

endmodule
