`timescale 1ns/1ps
module testbench;
localparam BIT_CYCLES=32;
localparam BIT_NS=BIT_CYCLES*10;
reg clk=0,rst=1,uart_rx=1;
wire uart_tx;
wire [7:0] led_en,led_cx,led_cx1;
reg [7:0] expected[0:255];
integer total=0,received=0,errors=0,j;
reg [7:0] actual;
always #5 clk=~clk;
task send_byte;
    input [7:0] value;
    integer k;
    begin
        uart_rx=0; #(BIT_NS);
        for(k=0;k<8;k=k+1) begin uart_rx=value[k]; #(BIT_NS); end
        uart_rx=1; #(BIT_NS);
    end
endtask //模拟电脑发送一个字节
initial begin
    forever begin
        @(negedge uart_tx);
        if (!rst) begin
            #(BIT_NS+BIT_NS/2);
            for(j=0;j<8;j=j+1) begin actual[j]=uart_tx; #(BIT_NS); end
            if (uart_tx!==1 || actual!==expected[received] || received>=total) begin
                $display("TX mismatch %d: got %h expected %h",received,actual,expected[received]);
                errors=errors+1;
            end
            received=received+1;
        end
    end
end //按串口协议检查实际输出
initial begin #5000000; $display("FAIL: timeout"); $finish; end
top #(.BIT_CYCLES(BIT_CYCLES),.SCAN_MAX(3)) dut (
 .clk(clk),.rst(rst),.uart_rx(uart_rx),.uart_tx(uart_tx),
 .led_en(led_en),.led_cx(led_cx),.led_cx1(led_cx1));
initial begin
    expected[0]=8'd43;
    expected[1]=8'd48;
    expected[2]=8'd48;
    expected[3]=8'd49;
    expected[4]=8'd53;
    expected[5]=8'd10;
    expected[6]=8'd43;
    expected[7]=8'd48;
    expected[8]=8'd48;
    expected[9]=8'd48;
    expected[10]=8'd51;
    expected[11]=8'd10;
    expected[12]=8'd43;
    expected[13]=8'd57;
    expected[14]=8'd56;
    expected[15]=8'd48;
    expected[16]=8'd49;
    expected[17]=8'd10;
    expected[18]=8'd45;
    expected[19]=8'd48;
    expected[20]=8'd48;
    expected[21]=8'd48;
    expected[22]=8'd57;
    expected[23]=8'd10;
    expected[24]=8'd43;
    expected[25]=8'd48;
    expected[26]=8'd48;
    expected[27]=8'd48;
    expected[28]=8'd51;
    expected[29]=8'd10;
    expected[30]=8'd43;
    expected[31]=8'd48;
    expected[32]=8'd48;
    expected[33]=8'd48;
    expected[34]=8'd48;
    expected[35]=8'd10;
    expected[36]=8'd43;
    expected[37]=8'd48;
    expected[38]=8'd49;
    expected[39]=8'd57;
    expected[40]=8'd56;
    expected[41]=8'd10;
    expected[42]=8'd43;
    expected[43]=8'd48;
    expected[44]=8'd48;
    expected[45]=8'd48;
    expected[46]=8'd48;
    expected[47]=8'd10;
    expected[48]=8'd43;
    expected[49]=8'd48;
    expected[50]=8'd48;
    expected[51]=8'd48;
    expected[52]=8'd51;
    expected[53]=8'd10;
    expected[54]=8'd43;
    expected[55]=8'd48;
    expected[56]=8'd48;
    expected[57]=8'd51;
    expected[58]=8'd50;
    expected[59]=8'd10;
    total=60;
    #100; rst=0; #100;
    send_byte("1");
    send_byte("2");
    send_byte("+");
    send_byte("3");
    send_byte("=");
    #100;
    send_byte("3");
    send_byte("6");
    send_byte("/");
    send_byte("1");
    send_byte("2");
    send_byte("=");
    #100;
    send_byte("9");
    send_byte("9");
    send_byte("*");
    send_byte("9");
    send_byte("9");
    send_byte("=");
    #100;
    send_byte("3");
    send_byte("-");
    send_byte("1");
    send_byte("2");
    send_byte("=");
    #100;
    if (dut.digits!==32'h00000009 || dut.minus!==8'h10 || dut.show!==8'h1F) errors=errors+1;
    send_byte("7");
    send_byte("/");
    send_byte("2");
    send_byte("=");
    #100;
    send_byte("0");
    send_byte("*");
    send_byte("9");
    send_byte("=");
    #100;
    send_byte("9");
    send_byte("9");
    send_byte("+");
    send_byte("9");
    send_byte("9");
    send_byte("=");
    #100;
    send_byte("9");
    send_byte("-");
    send_byte("9");
    send_byte("=");
    #100;
    send_byte("1");
    send_byte("+");
    send_byte("2");
    send_byte("=");
    #100;
    send_byte("4");
    send_byte("*");
    send_byte("8");
    send_byte("=");
    #100;
    wait(received==total); #2000;
    if (dut.digits!==32'h00000032 || dut.minus!==0) errors=errors+1;
    rst=1; #10;
    if (dut.digits!==0 || dut.u_control.count!==0) errors=errors+1;
    if (errors==0) $display("PASS: top UART, display and control tests");
    else $display("FAIL: %d errors",errors);
    $finish;
end //完成整机功能检查
endmodule
