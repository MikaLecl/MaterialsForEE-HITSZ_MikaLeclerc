module count_top (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       run_en,
    output wire [3:0] led
);
    wire [3:0] count_value;
    counter10 u_counter10 (
        .clk   (clk),
        .rst_n (rst_n),
        .en    (run_en),
        .count (count_value)
    );
    assign led = count_value;
endmodule
