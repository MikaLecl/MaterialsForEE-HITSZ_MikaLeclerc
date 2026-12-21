`timescale 1ns/1ps
module reg_en_sim ();
    reg clk;
    reg rst_n;
    reg en;
    reg [7:0] data_in;
    wire [7:0] data_out;
    reg_en u_reg_en (
        .clk(clk), .rst_n(rst_n), .en(en),
        .data_in(data_in), .data_out(data_out)
    );
    initial clk = 1'b0;
    always #5 clk = ~clk;
    initial begin
        rst_n = 1'b0;
        en = 1'b0;
        data_in = 8'd0;
        #2;
        @(negedge clk);
        rst_n = 1'b1;
        en = 1'b1;
        data_in = 8'd5;
        @(posedge clk); #1;
        $display("load: %d", data_out);
        @(negedge clk);
        en = 1'b0;
        data_in = 8'd9;
        @(posedge clk); #1;
        $display("hold: %d", data_out);
        $finish;
    end
endmodule
