load NMOS_01

box values -0.2um -1.0um 1.2um 1.2um

drc check
drc catchup
drc count
drc why

gds write NMOS_01.gds

puts "================================"
puts "GDSII EXPORT FINISHED"
puts "================================"

quit -noprompt
