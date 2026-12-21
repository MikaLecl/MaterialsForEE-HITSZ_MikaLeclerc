`timescale 1ns/1ps
// Manual stimulus, with VCD export added for VS Code waveform viewing.
module decoder_38_sim ();
    reg  [2:0] data_in;
    reg  [2:0] en;
    wire [7:0] data_out;
    decoder_38 u_decoder_38 (
        .en(en),
        .data_in(data_in),
        .data_out(data_out)
    );
    initial begin
        $dumpfile("decoder_38.vcd");
        $dumpvars(0, decoder_38_sim);
        en = 3'b000; data_in = 3'b000;
        #5 begin en = 3'b100; data_in = 3'b000; end
        #5 begin en = 3'b100; data_in = 3'b001; end
        #5 begin en = 3'b100; data_in = 3'b010; end
        #5 begin en = 3'b100; data_in = 3'b011; end
        #5 begin en = 3'b100; data_in = 3'b100; end
        #5 begin en = 3'b100; data_in = 3'b101; end
        #5 begin en = 3'b100; data_in = 3'b110; end
        #5 begin en = 3'b100; data_in = 3'b111; end
        #5 begin en = 3'b101; data_in = 3'b000; end
        #10 $finish;
    end
endmodule
