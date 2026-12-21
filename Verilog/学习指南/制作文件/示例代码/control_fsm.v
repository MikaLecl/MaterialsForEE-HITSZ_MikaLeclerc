module control_fsm (
    input  wire clk,
    input  wire rst_n,
    input  wire start,
    input  wire finish,
    output wire busy,
    output wire done
);
    localparam [1:0] IDLE = 2'd0;
    localparam [1:0] RUN  = 2'd1;
    localparam [1:0] DONE = 2'd2;
    reg [1:0] state;
    reg [1:0] next_state;
    always @(posedge clk or negedge rst_n) begin
        if (rst_n == 1'b0) begin
            state <= IDLE;
        end else begin
            state <= next_state;
        end
    end
    always @(*) begin
        case (state)
            IDLE: next_state = start ? RUN : IDLE;
            RUN:  next_state = finish ? DONE : RUN;
            DONE: next_state = IDLE;
            default: next_state = IDLE;
        endcase
    end
    assign busy = (state == RUN);
    assign done = (state == DONE);
endmodule
