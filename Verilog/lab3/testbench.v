`timescale 1ns/1ps

module testbench ();
    reg clk;
    reg rst;
    reg freq_ctrl;
    reg dir_ctrl;
    reg mode_sel;
    wire [7:0] led;

    flow_light u_light (
        .clk       (clk),
        .rst       (rst),
        .freq_ctrl (freq_ctrl),
        .dir_ctrl  (dir_ctrl),
        .mode_sel  (mode_sel),
        .led       (led)
    );

    defparam u_light.u_counter.CNT_FAST = 25'd6;
    defparam u_light.u_counter.CNT_SLOW = 25'd11;

    always #5 clk = ~clk;

    initial begin
        $dumpfile("flow_light.vcd");
        $dumpvars(0, testbench);
    end

    initial begin
        clk = 1'b0;
        rst = 1'b1;
        freq_ctrl = 1'b1;
        dir_ctrl = 1'b0;
        mode_sel = 1'b1;

        #20;
        rst = 1'b0;

        #560;
        freq_ctrl = 1'b0;

        #960;
        mode_sel = 1'b0;

        #960;
        $finish;
    end
endmodule