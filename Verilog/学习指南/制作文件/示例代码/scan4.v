module scan4 (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        scan_tick,
    input  wire [15:0] digits,
    output wire [6:0]  seg,
    output wire [3:0]  digit_en
);
    reg [1:0] scan_index;
    reg [3:0] digit_value;
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            scan_index <= 2'd0;
        end else if (scan_tick == 1'b1) begin
            scan_index <= scan_index + 2'd1;
        end else begin
            scan_index <= scan_index;
        end
    end
    always @(*) begin
        case (scan_index)
            2'd0: digit_value = digits[3:0];
            2'd1: digit_value = digits[7:4];
            2'd2: digit_value = digits[11:8];
            2'd3: digit_value = digits[15:12];
            default: digit_value = 4'd0;
        endcase
    end
    assign digit_en = 4'b0001 << scan_index;
    seg_decode u_seg_decode (
        .digit(digit_value), .seg(seg)
    );
endmodule
