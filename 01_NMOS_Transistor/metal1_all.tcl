load NMOS_01

# SOURCE
box values 0.12um 0.165um 0.29um 0.335um
paint mcon
box values 0.09um 0.105um 0.32um 0.395um
paint metal1

# DRAIN
box values 0.71um 0.165um 0.88um 0.335um
paint mcon
box values 0.68um 0.105um 0.91um 0.395um
paint metal1

# GATE
box values 0.415um 0.76um 0.585um 0.93um
paint mcon
box values 0.385um 0.70um 0.615um 0.99um
paint metal1

# BULK
box values 0.415um -0.71um 0.585um -0.54um
paint mcon
box values 0.385um -0.77um 0.615um -0.48um
paint metal1

# DRC VERIFICATION
box values -0.2um -1.0um 1.2um 1.2um
drc check
drc catchup
drc count
drc why

view
