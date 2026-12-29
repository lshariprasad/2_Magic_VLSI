load PMOS_01
select top cell
box values -0.5um -0.5um 3um 3.5um
drc check
drc catchup
drc count
drc why
puts "ERROR_GROUPS=[llength [drc listall why]]"
extract all
ext2spice lvs
ext2spice -o PMOS_01.spice
ext2spice cthresh 0
ext2spice -o PMOS_01_PEX.spice
gds write PMOS_01.gds
quit -noprompt
