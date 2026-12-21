
from coriolis.Hurricane import DebugSession

# Pb @(79,39) Metal2 loop.
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12391_new_n1502' ) )
# Pb @(194,79) Metal2 notch.
#DebugSession.addToTrace( katana.getCell().getNet( 'clk_root_br_tr_1' ) )
# Pb @(166,138) Non-reduced Metal3
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12391_new_n457' ) )
# [ERROR] Overlap in <HorizontalTrack [23] METAL2 @115000nm [-3500nm:1603500nm] [22/32]> between:
#   <id:36904 Horizontal abc_12461_new_n1076 METAL2 [235000nm 115000nm] [270000nm 115000nm] 2000nm rpD:2 bl:0 ------CG-----w--------tt-- [233500nm:271500nm] [233500nm:271500nm] 38000nm ------T---> 
#   <id:27692 Horizontal abc_12461_new_n343 METAL2 [235000nm 115000nm] [240000nm 115000nm] 2000nm rpD:1 bl:0 ------C-----W----------t-- [233500nm:241500nm] [233500nm:241500nm] 8000nm ------T--t> 
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12461_new_n1076' ) )
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12461_new_n343' ) )
# [ERROR] Overlap in <HorizontalTrack [4] METAL2 @20.0L [-3.5L:1603.5L] [11/16]> between:
#   <id:33116 Horizontal abc_12461_auto_rtlil_cc_3513_MuxGate_12076 METAL2 [1430.0L 20.0L] [1535.0L 20.0L] 2.0L 
# rpD:1 bl:0 ------CG----W------------- [1428.5L:1536.5L] [1428.5L:1536.5L] 108.0L ------T--->
#   <id:54325 Horizontal MOS6502_AXYS_0_1 METAL2 [1500.0L 20.0L] [1500.0L 20.0L] 2.0L rpD:0 bl:0 -----UC---T-----------bt-- [1498.5L:1501.5L] [1498.5L:1501.5L] 3.0L ------T--->
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12461_auto_rtlil_cc_3513_MuxGate_12076' ) )
#DebugSession.addToTrace( katana.getCell().getNet( 'MOS6502_AXYS_0_1' ) )
# [ERROR] Overlap in <HorizontalTrack [2] METAL2 @10.0L [-3.5L:1603.5L] [4/8]> between:
#   <id:66643 Horizontal abc_12461_new_n366 METAL2 [315.0L 10.0L] [460.0L 10.0L] 2.0L rpD:0 bl:0 ------CG--T-----------tb-- [313.5L:461.5L] [313.5L:461.5L] 148.0L ------T-s->
#   <id:47285 Horizontal MOS6502_state(1) METAL2 [420.0L 10.0L] [425.0L 10.0L] 2.0L rpD:0 bl:0 -----UC---T-----------tb-- [418.5L:426.5L] [418.5L:426.5L] 8.0L ------T--->
#DebugSession.addToTrace( katana.getCell().getNet( 'abc_12461_new_n366' ) )
#DebugSession.addToTrace( katana.getCell().getNet( 'MOS6502_state(1)' ) )
