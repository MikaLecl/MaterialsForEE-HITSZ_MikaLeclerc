module mux2 (
    input  wire sel,
    input  wire data_a,
    input  wire data_b,
    output wire data_y
);
    assign data_y = sel ? data_b : data_a;
endmodule
