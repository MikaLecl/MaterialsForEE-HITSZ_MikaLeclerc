set script_dir [file dirname [file normalize [info script]]]
set root [file normalize [file join $script_dir .. .. .. lab6 calculator]]
create_project lab6_calculator [file join $root vivado_project] -part xc7a35tcsg324-1
foreach f [glob -directory $root *.v] {
    if {[file tail $f] ne "testbench.v" && [file tail $f] ne "uart_recv_tb.v"} {
        add_files -norecurse $f
    }
}
add_files -fileset sim_1 -norecurse [list [file join $root uart_recv_tb.v] [file join $root testbench.v]]
set_property file_type Verilog [get_files *.v]
add_files -fileset constrs_1 -norecurse [file join $root pin.xdc]
set_property top top [get_filesets sources_1]
set_property top uart_recv_tb [get_filesets sim_1]
update_compile_order -fileset sources_1
update_compile_order -fileset sim_1
