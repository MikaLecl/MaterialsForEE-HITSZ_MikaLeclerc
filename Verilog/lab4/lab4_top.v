`timescale 1ns/1ps

module lab4_top #(
    parameter STUDENT_ID = 32'h25310598,
    parameter SCAN_CNT_MAX = 17'd99999,
    parameter KEY_CNT_MAX = 21'd1999999,
    parameter TIME_CNT_MAX = 24'd9999999
) (
    input  wire       clk,
    input  wire       rst,//S1
    input  wire       key_start,//S2，按一下暂停，再按继续
    input  wire       key_count,//S3
    input  wire       mode_sel,//1是学号，0是计数
    output wire [7:0] led_en,
    output wire [7:0] led_cx,//右边4位
    output wire [7:0] led_cx1//左边4位
);

    wire key_start_clean;
    wire key_count_clean;
    wire start_edge;
    wire raw_edge;
    wire clean_edge;
    wire scan_end;
    wire time_end;
    wire [24:0] scan_cnt;
    wire [24:0] time_cnt;
    wire [31:0] display;

    reg start_r0;
    reg start_r1;
    reg raw_r0;
    reg raw_r1;
    reg clean_r0;
    reg clean_r1;
    reg running;
    reg [7:0] count_raw;
    reg [7:0] count_clean;
    reg [7:0] count_time;
    reg [2:0] scan_sel;
    reg [3:0] digit;
    reg [7:0] seg;

    key_debounce #(.CNT_MAX(KEY_CNT_MAX)) u_debounce_start (
        .clk     (clk),
        .rst     (rst),
        .key_in  (key_start),
        .key_out (key_start_clean)
    );

    key_debounce #(.CNT_MAX(KEY_CNT_MAX)) u_debounce_count (
        .clk     (clk),
        .rst     (rst),
        .key_in  (key_count),
        .key_out (key_count_clean)
    );

    counter #(.CNT_MAX(SCAN_CNT_MAX)) u_counter_scan (
        .clk     (clk),
        .rst     (rst),
        .en      (1'b1),
        .cnt     (scan_cnt),
        .cnt_end (scan_end)
    );

    counter #(.CNT_MAX(TIME_CNT_MAX)) u_counter_time (
        .clk     (clk),
        .rst     (rst),
        .en      (running && !start_edge),
        .cnt     (time_cnt),
        .cnt_end (time_end)
    );

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            start_r0 <= 1'b0;
            start_r1 <= 1'b0;
        end
        else begin
            start_r0 <= key_start_clean;
            start_r1 <= start_r0;
        end
    end//消抖后的S2信号依次存入两级寄存器

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            raw_r0 <= 1'b0;
            raw_r1 <= 1'b0;
        end
        else begin
            raw_r0 <= key_count;
            raw_r1 <= raw_r0;
        end
    end//未消抖的S3信号依次存入两级寄存器

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            clean_r0 <= 1'b0;
            clean_r1 <= 1'b0;
        end
        else begin
            clean_r0 <= key_count_clean;
            clean_r1 <= clean_r0;
        end
    end//消抖后的S3信号依次存入两级寄存器

    assign start_edge = start_r0 & ~start_r1;
    assign raw_edge = raw_r0 & ~raw_r1;
    assign clean_edge = clean_r0 & ~clean_r1;

    always @(posedge clk or posedge rst) begin
        if (rst)
            running <= 1'b1;
        else if (start_edge)
            running <= ~running;
    end//复位后开始计数，S2每按一次就在暂停和继续之间切换

    always @(posedge clk or posedge rst) begin
        if (rst)
            count_raw <= 8'h00;
        else if (raw_edge) begin
            if (count_raw == 8'h99)
                count_raw <= 8'h00;
            else if (count_raw[3:0] == 4'd9)
                count_raw <= {count_raw[7:4] + 4'd1, 4'd0};
            else
                count_raw <= count_raw + 8'h01;
        end
    end//未消抖的S3

    always @(posedge clk or posedge rst) begin
        if (rst)
            count_clean <= 8'h00;
        else if (clean_edge) begin
            if (count_clean == 8'h99)
                count_clean <= 8'h00;
            else if (count_clean[3:0] == 4'd9)
                count_clean <= {count_clean[7:4] + 4'd1, 4'd0};
            else
                count_clean <= count_clean + 8'h01;
        end
    end//消抖后的S3

    always @(posedge clk or posedge rst) begin
        if (rst)
            count_time <= 8'h00;
        else if (time_end) begin
            if (count_time == 8'h20)
                count_time <= 8'h00;
            else if (count_time[3:0] == 4'd9)
                count_time <= {count_time[7:4] + 4'd1, 4'd0};
            else
                count_time <= count_time + 8'h01;
        end
    end//每0.1秒加1，按十进制00到20计数

    assign display = mode_sel ? STUDENT_ID :
                     {STUDENT_ID[7:0], count_raw, count_clean, count_time};

    always @(posedge clk or posedge rst) begin
        if (rst)
            scan_sel <= 3'd0;
        else if (scan_end)
            scan_sel <= scan_sel + 1'b1;
    end//每次扫描计时结束切换到下一个数码管

    always @(*) begin
        case (scan_sel)
            3'd0: digit = display[3:0];
            3'd1: digit = display[7:4];
            3'd2: digit = display[11:8];
            3'd3: digit = display[15:12];
            3'd4: digit = display[19:16];
            3'd5: digit = display[23:20];
            3'd6: digit = display[27:24];
            3'd7: digit = display[31:28];
            default: digit = 4'd0;
        endcase
    end//根据当前数码管编号，从display中选出它要显示的4位数据

    always @(*) begin
        case (digit)
            4'h0: seg = 8'hfc;
            4'h1: seg = 8'h60;
            4'h2: seg = 8'hda;
            4'h3: seg = 8'hf2;
            4'h4: seg = 8'h66;
            4'h5: seg = 8'hb6;
            4'h6: seg = 8'hbe;
            4'h7: seg = 8'he0;
            4'h8: seg = 8'hfe;
            4'h9: seg = 8'hf6;
            4'ha: seg = 8'hee;
            4'hb: seg = 8'h3e;
            4'hc: seg = 8'h9c;
            4'hd: seg = 8'h7a;
            4'he: seg = 8'h9e;
            4'hf: seg = 8'h8e;
            default: seg = 8'h00;
        endcase
    end//把当前数字译成数码管段码，段信号为1时亮，小数点不亮

    assign led_en = 8'b00000001 << scan_sel;
    assign led_cx = scan_sel[2] ? 8'h00 : seg;
    assign led_cx1 = scan_sel[2] ? seg : 8'h00;

endmodule
