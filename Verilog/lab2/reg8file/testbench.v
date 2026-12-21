`timescale 1ns/1ps

module testbench ();
    reg clk;
    reg clr;
    reg en;
    reg [7:0] d;
    reg [2:0] wsel;
    reg [2:0] rsel;
    wire [7:0] q;

    reg8file u_reg8file (
        .clk  (clk),
        .clr  (clr),
        .en   (en),
        .d    (d),
        .wsel (wsel),
        .rsel (rsel),
        .q    (q)
    );

    always #5 clk = ~clk;

    initial begin
        clk = 1'b0;
        clr = 1'b1;
        en = 1'b0;
        d = 8'h00;
        wsel = 3'd0;
        rsel = 3'd0;
        #1;

        #9;
        clr = 1'b0;
        en = 1'b1;
        wsel = 3'd2;
        d = 8'hA5;

        #10;
        wsel = 3'd5;
        d = 8'h3C;

        #10;
        en = 1'b0;
        wsel = 3'd2;
        d = 8'hFF;

        #2; rsel = 3'd2;
        #1;
        #3; rsel = 3'd5;
        #1;
        #3; rsel = 3'd2;
        #1;

        #1; clr = 1'b1;
        #1;
        #1; rsel = 3'd5;
        #1;
        #1; clr = 1'b0;

        #4;
        en = 1'b1;
        wsel = 3'd7;
        d = 8'h81;
        #10; en = 1'b0;
        #2; rsel = 3'd7;
        #1;
        #1; rsel = 3'd2;
        #1;
        #1; rsel = 3'd5;
        #1;
        #3;

        $finish;
    end
endmodule
