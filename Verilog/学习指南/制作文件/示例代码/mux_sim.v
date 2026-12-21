`timescale 1ns/1ps
module mux_sim ();
    reg        en;
    reg        mux_sel;
    reg  [3:0] input_a;
    reg  [3:0] input_b;
    wire [3:0] output_c;
    mux u_mux (
        .en(en), .mux_sel(mux_sel),
        .input_a(input_a), .input_b(input_b),
        .output_c(output_c)
    );
    initial begin
        en = 1'b0;
        mux_sel = 1'b0;
        input_a = 4'd5;
        input_b = 4'd3;
        #5 en = 1'b1;
        #5 mux_sel = 1'b1;
        #5 $finish;
    end
endmodule
