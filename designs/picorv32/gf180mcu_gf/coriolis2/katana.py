
from coriolis.Hurricane import DebugSession

# <id:868717 Vertical $abc$32073$new_n3277 Metal3 [475.16um 480.76um] ...> unrouted.
# <id:868822 Vertical $abc$32073$new_n3277 Metal3 [475.16um 480.76um] ...> unrouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n3277' ))
# id:820621 Vertical $abc$32073$new_n7648 Metal3 [381.64um 190.68um] ...> unrouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n7648' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n7645' ))
# <id:841672 Vertical $abc$32073$new_n7826 Metal3 [304.36um 427um] ...> unrouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n7825' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n8873' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n7826' ))
# <id:1039069 Vertical $abc$32073$new_n3387_hfns_2 Metal3 [252.28um 299.32um] ...> unrouted.
# <id:1045102 Horizontal $abc$32073$new_n6895 Metal2 [298.76um 303.8um] ...> unrouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n6895' ))
# [ERROR] Overlap in <HorizontalTrack [382] Metal2 @214.2um [-0.42um:619.78um] [306/512]> between:
#   <id:773123 Horizontal clk_root_bl_tl_br_2 Metal2 [96.6um 214.2um] [113.4um 214.2um] 0.28um rpD:3 bl:1 ------CG--------------tt-- [96.27um:113.73um] [96.27um:113.73um] 17.46um ------T-st>
#   <id:801188 Horizontal cpuregs[12][9] Metal2 [102.2um 214.2um] [115.14um 214.2um] 0.28um rpD:1 bl:0 ------CG----W---------t--- [101.87um:115.47um] [101.87um:115.47um] 13.6um ------T--->
#DebugSession.addToTrace( katana.getCell().getNet( 'clk_root_bl_tl_br_2' ))
#DebugSession.addToTrace( katana.getCell().getNet( 'cpuregs[12][9]' ))
# <id:1069545 Horizontal $abc$32073$new_n6785 Metal2 [170.315um 88.76um] ...> urouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n6785' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n6830' ))
# Pb: <id:821513 Horizontal $abc$32073$new_n5968 Metal2 [568.12um 355.32um] ...> unrouted
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n5968' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n6024' ))
# Pb: <id:820350 Vertical $abc$32073$new_n8632 Metal3 [202.44um 340.2um] ...> unrouted
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n8632' ))
# Pb: <id:1038487 Horizontal $abc$32073$new_n8986 Metal2 [525.56um 209.16um] ...> unrouted
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n8986' ))
# Post GCellsSegments rewrite.
# Pb: <id:776132 Horizontal $abc$32073$new_n8925 Metal2 [38.92um 173.88um] [43.96um 173.88um] ...> urouted.
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n8925' ))
# Pb: <id:827579 Vertical $abc$32073$new_n8317 Metal3 [373.24um 322.28um] ...> urouted
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n8317' ))
# [ERROR] Overlap in <HorizontalTrack [15] Metal2 @8.68um [-0.42um:619.78um] [107/128]> between:
#   <id:1057859 Horizontal $abc$32073$auto$rtlil.cc:3513:MuxGate$30900 Metal2 [501.48um 8.68um] [508.76um 8.68um] 0.28um rpD:0 bl:0 -----UC---TD--AS------tb-- [501.15um:509.09um] [501.15um:509.09um] 7.94um -----ST-st>
#   <id:878450 Vertical $abc$32073$auto$rtlil.cc:3513:MuxGate$30836 Metal2 [505.4um 8.68um] [505.4um 9.24um] 0.38um rpD:0 bl:0 -X---UC---TD---------Pb--- [505.07um:505.73um] [505.07um:505.73um] 0.66um --P---T---> 
#   TargetU:509.09um SourceU:505.07um
# Event 149570,0, 31.24: &<id:878450 ...>
# Event 149586,0,   680: &<id:1057859 ...>
#   --> id:1020823 Vertical 
#   Event 153630,0,3613.63: &<id:1020823 
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$auto$rtlil.cc:3513:MuxGate$30900' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$auto$rtlil.cc:3513:MuxGate$30836' ))
# ERROR] Overlap in <HorizontalTrack [157] Metal2 @88.2um [-0.42um:619.78um] [363/512]> between: 
#   <id:910671 Horizontal cpuregs[27][15] Metal2 [283.08um 88.2um] [287.56um 88.2um] 0.28um rpD:1 bl:0 -----UC-----W------------- [282.75um:287.89um] [282.75um:287.89um] 5.14um ------T--->
#   <id:892324 Horizontal $\cpuregs$rdreg[0]$q[2]_hfns_0 Metal2 [288.68um 88.2um] [289.24um 88.2um] 0.28um rpD:1 bl:0 ------C-----W---------t--- [288.35um:289.57um] [285.55um:289.57um] 4.02um ------T--->
#   TargetU:287.89um SourceU:285.55um
# Event 19445,0,6270.92: &<id:892324 Horizontal $\cpuregs$rdreg[0]$q[2]_hfns_0 
# Event 27721,0,2227.68: &<id:910671 Horizontal cpuregs[27][15]
# Event 188140,0,20588.6: &<id:754556 Vertical $\cpuregs$rdreg[0]$q[2]_hfns_0 Metal3
#DebugSession.addToTrace( katana.getCell().getNet( 'cpuregs[27][15]' ))
#DebugSession.addToTrace( katana.getCell().getNet( '$\cpuregs$rdreg[0]$q[2]_hfns_0' ))
# Pb: <id:1045497 Horizontal $abc$32073$new_n6895 Metal2 [297.64um 303.8um] ...> unrouted
#
# Event 12583,0, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 12583,0, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 12588,0, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 12589,4, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 31896,0, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...> ripup:8 inserted
# Event 56525,4, 19749: &<id:784592 Horizontal $abc$32073$new_n6895 Metal2 ...> ripup:9 inserted
#
# Event 56528,1,2870.2: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
#   Event 56529,0, 523.6: &<id:1045497 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 71091,0,5401.4: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
#   Event 169757,3, 523.6: &<id:1045497 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 169758,4,5401.4: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
#   Event 169759,3, 523.6: &<id:1045497 Horizontal $abc$32073$new_n6895 Metal2 ...>
# Event 169761,4,5401.4: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
# Event 169767,3,5401.4: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
# Event 170830,0,7932.6: &<id:980490 Vertical $abc$32073$new_n6895 Metal3 ...>
#
#DebugSession.addToTrace( katana.getCell().getNet( '$abc$32073$new_n6895' ))
