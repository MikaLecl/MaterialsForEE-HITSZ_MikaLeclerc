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

module light (
    input  wire       clk,
    input  wire       rst,
    input  wire       freq_ctrl,
    input  wire       dir_ctrl,//1->，0<-
    input  wire       mode_sel,//1是一个灯，0是两个灯
    output reg  [7:0] led
);

    wire [24:0] count_value;
    wire cnt_end;
    reg mode_last;

    counter u_counter (
        .clk       (clk),
        .rst       (rst),
        .freq_ctrl (freq_ctrl),
        .cnt_end   (cnt_end),
        .cnt       (count_value)
    );

always @(posedge clk or posedge rst) begin
    if (rst) begin
        led <= 8'b00000001;
        mode_last <= 1'b1;
    end
    else if (cnt_end) begin
        mode_last <= mode_sel;

        if (mode_sel != mode_last) begin
            if (mode_sel)
                led <= 8'b00000001;
            else
                led <= 8'b00000011;
        end
        else if (mode_sel) begin
            if (!dir_ctrl)
                led <= {led[6:0], led[7]};
            else
                led <= {led[0], led[7:1]};
        end
        else begin
            if (!dir_ctrl)
                led <= {led[5:0], led[7:6]};
            else
                led <= {led[1:0], led[7:2]};
        end
    end
end

endmodule