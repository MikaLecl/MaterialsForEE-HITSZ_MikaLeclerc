module reg8file (
    input  wire clk,  
    input  wire clr,    
    input  wire en,
    input  wire [7:0] d,
    input  wire [2:0] wsel,
    input  wire [2:0] rsel,
    output reg  [7:0] q    
);
reg [7:0] regfile [7:0];
always @(posedge clk or posedge clr) begin
    if (clr) begin
        regfile[0] <= 8'b00000000;
        regfile[1] <= 8'b00000000;
        regfile[2] <= 8'b00000000;
        regfile[3] <= 8'b00000000;
        regfile[4] <= 8'b00000000;
        regfile[5] <= 8'b00000000;
        regfile[6] <= 8'b00000000;
        regfile[7] <= 8'b00000000;
    end
    else if (en) begin
        case (wsel)
            3'b000: regfile[0] <= d;
            3'b001: regfile[1] <= d;
            3'b010: regfile[2] <= d;
            3'b011: regfile[3] <= d;
            3'b100: regfile[4] <= d;
            3'b101: regfile[5] <= d;
            3'b110: regfile[6] <= d;
            3'b111: regfile[7] <= d;
        endcase
    end
end
always @(*) begin
    case (rsel)
        3'b000: q = regfile[0];
        3'b001: q = regfile[1];
        3'b010: q = regfile[2];
        3'b011: q = regfile[3];
        3'b100: q = regfile[4];
        3'b101: q = regfile[5];
        3'b110: q = regfile[6];
        3'b111: q = regfile[7];
    endcase
end
endmodule