load NMOS_01

select top cell

extract all

exttospice default
exttospice lvs off
exttospice cthresh 0
exttospice rthresh 0
exttospice subcircuit on

exttospice -o NMOS_01_PEX.spice

puts "================================"
puts "PARASITIC EXTRACTION FINISHED"
puts "================================"

quit -noprompt
