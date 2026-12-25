
load NMOS_01

# =========================
# SOURCE
# =========================

box values 0.12um 0.165um 0.29um 0.335um
paint mcon

box values 0.055um 0.075um 0.355um 0.425um
paint metal1

# =========================
# DRAIN
# =========================

box values 0.71um 0.165um 0.88um 0.335um
paint mcon

box values 0.645um 0.075um 0.945um 0.425um
paint metal1

# =========================
# GATE
# =========================

box values 0.415um 0.76um 0.585um 0.93um
paint mcon

box values 0.35um 0.67um 0.65um 1.02um
paint metal1

# =========================
# BULK
# =========================

box values 0.415um -0.71um 0.585um -0.54um
paint mcon

box values 0.35um -0.80um 0.65um -0.45um
paint metal1

# =========================
# DRC VERIFICATION
# =========================

box values -0.2um -1.0um 1.2um 1.2um

drc check
drc catchup
drc count
drc why

view

puts "================================"
puts "METAL 1 ROUTING FINISHED"
puts "CHECK DRC BEFORE SAVING"
puts "================================"

