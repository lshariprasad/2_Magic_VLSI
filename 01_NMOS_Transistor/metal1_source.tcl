load NMOS_01

# Source MCON
box values 0.12um 0.165um 0.29um 0.335um
paint mcon

# Source Metal 1
box values 0.09um 0.105um 0.32um 0.395um
paint metal1

# DRC verification
box values -0.2um -1.0um 1.2um 1.2um
drc check
drc catchup
drc count
drc why

view
