load CMOS_INVERTER_01
select top cell
expand

box values 0um 0um 4um 6um

drc check
drc catchup
drc count
drc why

extract all

ext2spice lvs
ext2spice cthresh 0
ext2spice -o CMOS_INVERTER_01_PEX.spice

gds write CMOS_INVERTER_01.gds

quit -noprompt
