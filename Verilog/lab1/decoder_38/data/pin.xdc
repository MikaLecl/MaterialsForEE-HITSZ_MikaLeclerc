# EGO1 only: xc7a35tcsg324-1; all signals use LVCMOS33.
set_property -dict {PACKAGE_PIN P3 IOSTANDARD LVCMOS33} [get_ports {en[0]}]; # SW5
set_property -dict {PACKAGE_PIN P4 IOSTANDARD LVCMOS33} [get_ports {en[1]}]; # SW6
set_property -dict {PACKAGE_PIN P5 IOSTANDARD LVCMOS33} [get_ports {en[2]}]; # SW7
set_property -dict {PACKAGE_PIN R1 IOSTANDARD LVCMOS33} [get_ports {data_in[0]}]; # SW0
set_property -dict {PACKAGE_PIN N4 IOSTANDARD LVCMOS33} [get_ports {data_in[1]}]; # SW1
set_property -dict {PACKAGE_PIN M4 IOSTANDARD LVCMOS33} [get_ports {data_in[2]}]; # SW2
set_property -dict {PACKAGE_PIN K2 IOSTANDARD LVCMOS33} [get_ports {data_out[0]}]; # LD2_0
set_property -dict {PACKAGE_PIN J2 IOSTANDARD LVCMOS33} [get_ports {data_out[1]}]; # LD2_1
set_property -dict {PACKAGE_PIN J3 IOSTANDARD LVCMOS33} [get_ports {data_out[2]}]; # LD2_2
set_property -dict {PACKAGE_PIN H4 IOSTANDARD LVCMOS33} [get_ports {data_out[3]}]; # LD2_3
set_property -dict {PACKAGE_PIN J4 IOSTANDARD LVCMOS33} [get_ports {data_out[4]}]; # LD2_4
set_property -dict {PACKAGE_PIN G3 IOSTANDARD LVCMOS33} [get_ports {data_out[5]}]; # LD2_5
set_property -dict {PACKAGE_PIN G4 IOSTANDARD LVCMOS33} [get_ports {data_out[6]}]; # LD2_6
set_property -dict {PACKAGE_PIN F6 IOSTANDARD LVCMOS33} [get_ports {data_out[7]}]; # LD2_7
