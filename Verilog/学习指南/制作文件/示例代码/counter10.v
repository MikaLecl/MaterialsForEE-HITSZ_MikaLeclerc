module counter10 (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       en,
    output reg  [3:0] count
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            count <= 4'd0;
        end else if (en == 1'b1) begin
            if (count == 4'd9) begin
                count <= 4'd0;
            end else begin
                count <= count + 4'd1;
            end
        end else begin
            count <= count;
        end
    end
endmodule
