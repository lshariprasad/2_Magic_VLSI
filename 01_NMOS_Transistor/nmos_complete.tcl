
load NMOS_01

# SOURCE TERMINAL
box values 0.18um 0.225um 0.23um 0.275um
label S center metal1
port make 3

# DRAIN TERMINAL
box values 0.77um 0.225um 0.82um 0.275um
label D center metal1
port make 1

# GATE TERMINAL
box values 0.475um 0.82um 0.525um 0.87um
label G center metal1
port make 2

# BULK TERMINAL
box values 0.475um -0.65um 0.525um -0.60um
label B center metal1
port make 4

# DESIGN RULE CHECK
box values -0.2um -1.0um 1.2um 1.2um
drc check
drc catchup
drc count
drc why

# SAVE LAYOUT
save NMOS_01

# EXTRACT ELECTRICAL NETLIST
extract all
ext2spice lvs
ext2spice

# DISPLAY EXTRACTED NETLIST
puts "===================================="
puts "EXTRACTED NMOS SPICE NETLIST"
puts "===================================="

if {[file exists NMOS_01.spice]} {
    puts [exec cat NMOS_01.spice]
}

# ENLARGE LAYOUT WINDOW
catch {wm geometry .layout1 1400x850+20+20}
catch {wm state .layout1 zoomed}

# FIT COMPLETE TRANSISTOR
view
box remove

puts "===================================="
puts "NMOS PROCESS FINISHED"
puts "VERIFY DRC AND SPICE NETLIST"
puts "===================================="

