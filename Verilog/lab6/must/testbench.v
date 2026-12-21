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
reg key_send=0;
integer n;
top #(.BIT_CYCLES(BIT_CYCLES),.SCAN_MAX(3),.KEY_MAX(3),.GROUP("18")) dut (
 .clk(clk),.rst(rst),.uart_rx(uart_rx),.key_send(key_send),.uart_tx(uart_tx),
 .led_en(led_en),.led_cx(led_cx),.led_cx1(led_cx1));
initial begin
    expected[0]=8'd49;
    expected[1]=8'd56;
    expected[2]=8'd43;
    expected[3]=8'd50;
    expected[4]=8'd48;
    expected[5]=8'd50;
    expected[6]=8'd53;
    expected[7]=8'd51;
    expected[8]=8'd49;
    expected[9]=8'd48;
    expected[10]=8'd53;
    expected[11]=8'd57;
    expected[12]=8'd56;
    expected[13]=8'd49;
    expected[14]=8'd56;
    expected[15]=8'd43;
    expected[16]=8'd50;
    expected[17]=8'd48;
    expected[18]=8'd50;
    expected[19]=8'd53;
    expected[20]=8'd51;
    expected[21]=8'd49;
    expected[22]=8'd48;
    expected[23]=8'd53;
    expected[24]=8'd57;
    expected[25]=8'd56;
    expected[26]=8'd49;
    expected[27]=8'd56;
    expected[28]=8'd43;
    expected[29]=8'd50;
    expected[30]=8'd48;
    expected[31]=8'd50;
    expected[32]=8'd53;
    expected[33]=8'd51;
    expected[34]=8'd49;
    expected[35]=8'd48;
    expected[36]=8'd53;
    expected[37]=8'd57;
    expected[38]=8'd56;
    expected[39]=8'd49;
    expected[40]=8'd56;
    expected[41]=8'd43;
    expected[42]=8'd50;
    expected[43]=8'd48;
    expected[44]=8'd50;
    expected[45]=8'd53;
    expected[46]=8'd51;
    expected[47]=8'd49;
    expected[48]=8'd48;
    expected[49]=8'd53;
    expected[50]=8'd57;
    expected[51]=8'd56;
    expected[52]=8'd49;
    expected[53]=8'd56;
    expected[54]=8'd43;
    expected[55]=8'd50;
    expected[56]=8'd48;
    expected[57]=8'd50;
    expected[58]=8'd53;
    expected[59]=8'd51;
    expected[60]=8'd49;
    expected[61]=8'd48;
    expected[62]=8'd53;
    expected[63]=8'd57;
    expected[64]=8'd56;
    expected[65]=8'd49;
    expected[66]=8'd56;
    expected[67]=8'd43;
    expected[68]=8'd50;
    expected[69]=8'd48;
    expected[70]=8'd50;
    expected[71]=8'd53;
    expected[72]=8'd51;
    expected[73]=8'd49;
    expected[74]=8'd48;
    expected[75]=8'd53;
    expected[76]=8'd57;
    expected[77]=8'd56;
    expected[78]=8'd49;
    expected[79]=8'd56;
    expected[80]=8'd43;
    expected[81]=8'd50;
    expected[82]=8'd48;
    expected[83]=8'd50;
    expected[84]=8'd53;
    expected[85]=8'd51;
    expected[86]=8'd49;
    expected[87]=8'd48;
    expected[88]=8'd53;
    expected[89]=8'd57;
    expected[90]=8'd56;
    expected[91]=8'd49;
    expected[92]=8'd56;
    expected[93]=8'd43;
    expected[94]=8'd50;
    expected[95]=8'd48;
    expected[96]=8'd50;
    expected[97]=8'd53;
    expected[98]=8'd51;
    expected[99]=8'd49;
    expected[100]=8'd48;
    expected[101]=8'd53;
    expected[102]=8'd57;
    expected[103]=8'd56;
    total=104;
    #100; rst=0; #100;
    if (dut.show!==8'hC0) errors=errors+1;
    send_byte("A"); send_byte("B"); #100;
    if (dut.digits[23:0]!==24'hAB || dut.show!==8'hC3) errors=errors+1;
    send_byte("C"); send_byte("D"); send_byte("E"); send_byte("F"); send_byte("1");
    send_byte(8'h0A); #100;
    if (dut.digits[23:0]!==24'hBCDEF1 || dut.show!==8'hFF) errors=errors+1;
    key_send=1; #10; key_send=0; #100;
    if (dut.u_control.pending!==0) errors=errors+1;
    key_send=1; #20000; key_send=0; #200;
    for(n=0;n<7;n=n+1) begin key_send=1; #200; key_send=0; #200; end
    wait(received==total); #2000;
    if (dut.digits[31:24]!==8'h04) errors=errors+1;
    rst=1; #10;
    if (dut.show!==8'hC0 || dut.digits!==0) errors=errors+1;
    if (errors==0) $display("PASS: top UART, display and control tests");
    else $display("FAIL: %d errors",errors);
    $finish;
end //完成整机功能检查
endmodule
