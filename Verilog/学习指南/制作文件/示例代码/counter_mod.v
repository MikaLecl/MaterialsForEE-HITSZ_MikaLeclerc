module counter_mod #(
    parameter WIDTH = 4,
    parameter [WIDTH-1:0] LAST = 9
)(
    input  wire             clk,
    input  wire             rst_n,
    input  wire             en,
    output reg  [WIDTH-1:0]  count
);
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            count <= {WIDTH{1'b0}};
        end else if (en == 1'b1) begin
            if (count == LAST) begin
                count <= {WIDTH{1'b0}};
            end else begin
                count <= count + 1'b1;
            end
        end else begin
            count <= count;
        end
    end
endmodule
