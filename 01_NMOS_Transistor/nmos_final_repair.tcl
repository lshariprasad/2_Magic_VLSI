
load NMOS_01

# REMOVE INCORRECT LABELS
box values -0.2um -1.0um 1.2um 1.2um
erase labels

# RESTORE CORRECTED METAL 1 ROUTING
source metal1_corrected.tcl

# SOURCE
box values 0.18um 0.225um 0.23um 0.275um
label S center metal1
port make 3

# DRAIN
box values 0.77um 0.225um 0.82um 0.275um
label D center metal1
port make 1

# GATE
box values 0.475um 0.82um 0.525um 0.87um
label G center metal1
port make 2

# BULK
box values 0.475um -0.65um 0.525um -0.60um
label B center metal1
port make 4

# VERIFY DESIGN RULES
box values -0.2um -1.0um 1.2um 1.2um
drc check
drc catchup
drc count
drc why

# SAVE CORRECTED LAYOUT
save NMOS_01

# EXTRACT NETLIST
extract all
ext2spice lvs
ext2spice

# VERIFY SAVED FILES
puts "===== EXTRACTED SPICE ====="
puts [exec cat NMOS_01.spice]

puts "===== SAVED LAYOUT ====="
puts [exec cat NMOS_01.mag]

view
box remove

