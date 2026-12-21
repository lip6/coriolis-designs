
from coriolis.Hurricane import DebugSession

# [BUG] GCell::removeHSegment():
#   <id:1937412 Horizontal subckt_924_cv32e40p_alu$cv32e40p_core.ex_stage_i.alu_i_f_$abc$178260$new_n3701
#               Metal2 [251.72um 847um] [259um 847um] 0.28um rpD:3 bl:0 ------CG--------------tt--
#               [251.39um:259.33um]>
#   do not go through <id:1660564 Anabatic::GCell <Box 264.88um 846.72um 271.0399um 851.76um> ----------M---S,i-A--- 2>.
#DebugSession.addToTrace( katana.getCell().getNet( 'subckt_924_cv32e40p_alu$cv32e40p_core.ex_stage_i.alu_i_f_$abc$178260$new_n3701' ))
# [BUG] GCell::removeHSegment():
#DebugSession.addToTrace( katana.getCell().getNet( 'subckt_924_cv32e40p_alu$cv32e40p_core.ex_stage_i.alu_i_f_$abc$178260$new_n3423' ))
#DebugSession.addToTrace( katana.getCell().getNet( 'alu_operand_b_ex[7]' ))
# Pb: &<id:2223633 Horizontal subckt_926_cv32e40p_id_stage$cv32e40p_core.id_stage_i_f_subckt_2333_cv32e40p_decoder$cv32e40p_core.id_stage_i.decoder_i_f_$abc$170561$new_n111
#                  Metal2 [335.16um 607.32um] [350.84um 607.32um] 0.28um
#                  rpD:1 bl:0 ------CG----W---------t--- [334.83um:351.17um] [329.23um:351.17um] 21.94um --------s->
#DebugSession.addToTrace( katana.getCell().getNet( 'subckt_926_cv32e40p_id_stage$cv32e40p_core.id_stage_i_f_subckt_2333_cv32e40p_decoder$cv32e40p_core.id_stage_i.decoder_i_f_$abc$170561$new_n111' ))
# [ERROR] Overlap in <HorizontalTrack [2002] Metal2 @1121.4um [-0.42um:1254.82um] [747/1024]> between:
#   <id:2693263 Horizontal subckt_924_cv32e40p_alu$cv32e40p_core.ex_stage_i.alu_i_f_$abc$178260$new_n511 Metal2 [163.8um 1121.4um] [166.6um 1121.4um] 0.28um rpD:1 bl:0 ------C-----W----------t-- [163.47um:166.93um] [163.47um:166.93um] 3.46um ------T--->
#   <id:2525106 Horizontal clk Metal2 [166.51um 1121.4um] [167.72um 1121.4um] 0.28um rpD:1 bl:0 ------C-----W---------t--- [166.37um:168.05um] [166.37um:168.05um] 1.68um ------T--->
#   TargetU:166.93um SourceU:166.37um
#DebugSession.addToTrace( katana.getCell().getNet( 'clk' ))
#DebugSession.addToTrace( katana.getCell().getNet( 'subckt_924_cv32e40p_alu$cv32e40p_core.ex_stage_i.alu_i_f_$abc$178260$new_n511' ))
