`timescale 1ns/1ps

module testbench ();
    reg clk;
    reg clr;
    reg en;
    reg d;
    wire q;

    initial begin
        // 0-10 ns: reset and initialize all inputs.
        clr = 1'b1;
        en  = 1'b0;
        clk = 1'b0;
        d   = 1'b0;
        #10;

        // 10-40 ns: enable writing; apply 1, 0, then 1.
        clr = 1'b0;
        en  = 1'b1;
        d   = 1'b1;
        #10 d = 1'b0;
        #10 d = 1'b1;
        #10;

        // 40-50 ns: disable writing; q must hold its stored value.
        en = 1'b0;
        d  = 1'b0;
        #10 clr = 1'b1; // Asynchronous clear, between rising edges.
        #50 $finish;
    end

    // Toggle every 5 ns: period = 10 ns, frequency = 100 MHz.
    always #5 clk = ~clk;

    dff u_dff (
        .clk (clk),
        .clr (clr),
        .en  (en),
        .d   (d),
        .q   (q)
    );
endmodule
