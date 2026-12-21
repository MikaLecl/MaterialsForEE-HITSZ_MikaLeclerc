`timescale 1ns/1ps

module testbench;

    reg clk;
    reg rst;
    reg key_start;
    reg key_count;
    reg mode_sel;
    wire [7:0] led_en;
    wire [7:0] led_cx;
    wire [7:0] led_cx1;

    lab4_top #(
        .SCAN_CNT_MAX (17'd9),
        .KEY_CNT_MAX  (21'd9),
        .TIME_CNT_MAX (24'd49)
    ) u_lab4_top (
        .clk       (clk),
        .rst       (rst),
        .key_start (key_start),
        .key_count (key_count),
        .mode_sel  (mode_sel),
        .led_en    (led_en),
        .led_cx    (led_cx),
        .led_cx1   (led_cx1)
    );

    always #5 clk = ~clk;

    initial begin
        $dumpfile("lab4.vcd");
        $dumpvars(0, testbench);
    end

    initial begin
        clk = 1'b0;
        rst = 1'b1;
        key_start = 1'b0;
        key_count = 1'b0;
        mode_sel = 1'b1;

        #20 rst = 1'b0;
        #1800 mode_sel = 1'b0;

        #100 key_count = 1'b1;
        #30 key_count = 1'b0;
        #20 key_count = 1'b1;
        #40 key_count = 1'b0;
        #30 key_count = 1'b1;
        #500 key_count = 1'b0;
        #30 key_count = 1'b1;
        #20 key_count = 1'b0;
        #40 key_count = 1'b1;
        #30 key_count = 1'b0;

        #500 key_count = 1'b1;
        #20 key_count = 1'b0;
        #30 key_count = 1'b1;
        #30 key_count = 1'b0;
        #20 key_count = 1'b1;
        #500 key_count = 1'b0;
        #20 key_count = 1'b1;
        #30 key_count = 1'b0;
        #30 key_count = 1'b1;
        #20 key_count = 1'b0;

        #500 key_start = 1'b1;
        #30 key_start = 1'b0;
        #20 key_start = 1'b1;
        #500 key_start = 1'b0;
        #30 key_start = 1'b1;
        #20 key_start = 1'b0;

        #1500 key_start = 1'b1;
        #20 key_start = 1'b0;
        #30 key_start = 1'b1;
        #500 key_start = 1'b0;
        #20 key_start = 1'b1;
        #30 key_start = 1'b0;

        #12000 mode_sel = 1'b1;
        #1600 rst = 1'b1;
        #30 rst = 1'b0;
        #1000 $finish;
    end

endmodule
