`timescale 1ns/1ps
module mux_check ();
    reg [9:0] stimulus;
    wire [3:0] result;
    mux u_mux (
        .en(stimulus[9]), .mux_sel(stimulus[8]),
        .input_a(stimulus[7:4]), .input_b(stimulus[3:0]),
        .output_c(result)
    );
    task check;
        input [9:0] value;
        input [3:0] expected;
        begin
            stimulus = value;
            #1;
            if (result !== expected) begin
                $display("FAIL got=%h expect=%h",
                         result, expected);
                $finish;
            end
        end
    endtask
    initial begin
        check(10'b0_0_0101_0011, 4'd15);
        check(10'b1_0_0101_0011, 4'd8);
        check(10'b1_1_0101_0011, 4'd2);
        check(10'b1_1_0011_0011, 4'd0);
        $display("PASS: 4 checks");
        $finish;
    end
endmodule
