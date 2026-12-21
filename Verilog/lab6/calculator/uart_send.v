`timescale 1ns / 1ps

module uart_send #(parameter BIT_CYCLES = 10416) (
    input wire clk,
    input wire rst,
    input wire valid,
    input wire [7:0] data,
    output reg dout
);

localparam IDLE  = 2'b00;
localparam START = 2'b01;
localparam DATA  = 2'b10;
localparam STOP  = 2'b11;

localparam [13:0] BAUD_MAX = BIT_CYCLES-1;
reg [1:0] current_state;
reg [1:0] next_state;
reg [7:0] data_reg;
reg [2:0] bit_index;
wire [13:0] baud_cnt;
wire baud_end;

counter #(.WIDTH(14)) u_baud_counter (
    .clk(clk),
    .rst(rst),
    .en(current_state != IDLE),
    .cnt_max(BAUD_MAX),
    .cnt(baud_cnt),
    .cnt_end(baud_end)
);

always @(posedge clk or posedge rst) begin
    if (rst)
        current_state <= IDLE;
    else
        current_state <= next_state;
end

always @(*) begin
    next_state = current_state;
    case (current_state)
        IDLE: begin
            if (valid)
                next_state = START;
        end
        START: begin
            if (baud_end)
                next_state = DATA;
        end
        DATA: begin
            if (baud_end && bit_index == 3'd7)
                next_state = STOP;
        end
        STOP: begin
            if (baud_end)
                next_state = IDLE;
        end
        default: next_state = IDLE;
    endcase
end //判断次态

always @(posedge clk or posedge rst) begin
    if (rst)
        dout <= 1'b1;
    else begin
        case (current_state)
            START: dout <= 1'b0;
            DATA: dout <= data_reg[bit_index];
            default: dout <= 1'b1;
        endcase
    end
end

always @(posedge clk or posedge rst) begin
    if (rst)
        data_reg <= 8'd0;
    else if (current_state == IDLE && valid)
        data_reg <= data;
end //保存本次发送的数据

always @(posedge clk or posedge rst) begin
    if (rst)
        bit_index <= 3'd0;
    else if (current_state != DATA)
        bit_index <= 3'd0;
    else if (baud_end)
        bit_index <= bit_index + 1'b1;
end

endmodule
