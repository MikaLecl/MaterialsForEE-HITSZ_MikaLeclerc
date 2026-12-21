# Run with Vivado: vivado -mode batch -source create_project.tcl
set source_dir [file dirname [file normalize [info script]]]
set project_name decoder_38
set project_dir [file join $source_dir vivado $project_name]
if {[file exists [file join $project_dir ${project_name}.xpr]]} {
    error "Project already exists. Open the existing .xpr file instead."
}
create_project $project_name $project_dir -part xc7a35tcsg324-1
set_property target_language Verilog [current_project]
add_files [file join $source_dir src decoder_38.v]
add_files -fileset sim_1 [file join $source_dir sim decoder_38_sim.v]
add_files -fileset constrs_1 [file join $source_dir data pin.xdc]
set_property top decoder_38 [get_filesets sources_1]
set_property top decoder_38_sim [get_filesets sim_1]
set_property xsim.simulate.runtime 100ns [get_filesets sim_1]
update_compile_order -fileset sources_1
update_compile_order -fileset sim_1
puts "Created EGO1 project: [file join $project_dir ${project_name}.xpr]"
