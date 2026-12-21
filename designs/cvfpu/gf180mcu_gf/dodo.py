
from doit          import get_var
from pdks.gf180mcu import setup
setup( useHV=True )

DOIT_CONFIG = { 'verbosity' : 2 }

from coriolis.designflow.task     import Tasks
from coriolis.designflow.cougar   import Cougar
from coriolis.designflow.lvx      import Lvx
from coriolis.designflow.x2y      import x2y
from coriolis.designflow.tasyagle import TasYagle, STA, XTas
from coriolis.designflow.druc     import Druc
from coriolis.designflow.pnr      import PnR
from coriolis.designflow.yosys    import Yosys
from coriolis.designflow.klayout  import Klayout, ShowDRC
from coriolis.designflow.blif2vst import Blif2Vst
from coriolis.designflow.copy     import Copy
from coriolis.designflow.alias    import Alias
from coriolis.designflow.clean    import Clean
from pdks.gf180mcu.designflow.drc import DRC
import doDesign

reuseBlif          = get_var( 'reuse-blif', None )
doDesign.variant   = 'full'
PnR.textMode       = True
#drcFlags           = DRC.SHOW_ERRORS
drcFlags           = 0
designName         = 'cvfpu_{}_synth'.format( doDesign.variant )

pnrFiles = [ f'{designName}_cts_r.gds'
           , f'{designName}_cts_r.spi'
           ]

if reuseBlif:
    ruleYosys = Copy.mkRule( 'yosys', f'{designName}.blif', './non_generateds/{}.{}.blif'.format( designName, reuseBlif ))
else:
    ruleYosys = Yosys.mkRule( 'yosys', f'{designName}.v' )
rulePnR     = PnR    .mkRule( 'pnr', pnrFiles, [ruleYosys], doDesign.scriptMain )
staLayout = rulePnR.file_target( 1 )
#ruleSTA     = STA    .mkRule( 'sta'     , staLayout )
#ruleXTas    = XTas   .mkRule( 'xtas'    , ruleSTA.file_target(0) )
ruleGds     = Alias  .mkRule( 'gds'     , [rulePnR] )
ruleDRC     = DRC    .mkRule( 'drc'     , [rulePnR], DRC.GF180MCU_C|DRC.ANTENNA|drcFlags )
ruleCgt     = PnR    .mkRule( 'cgt'     )
ruleKlayout = Klayout.mkRule( 'klayout' )
ruleClean   = Clean  .mkRule()
