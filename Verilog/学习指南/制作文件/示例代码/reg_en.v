module reg_en (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       en,
    input  wire [7:0] data_in,
    output reg  [7:0] data_out
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            data_out <= 8'd0;
        end else if (en == 1'b1) begin
            data_out <= data_in;
        end else begin
            data_out <= data_out;
        end
    end
endmodule
