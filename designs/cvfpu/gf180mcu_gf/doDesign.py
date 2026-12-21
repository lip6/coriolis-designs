#!/usr/bin/env python3

import sys
import os
import traceback
from   coriolis            import Cfg, CRL
from   coriolis.Hurricane  import DbU, Breakpoint, DataBase, Library
from   coriolis.helpers.io import ErrorMessage, WarningMessage, catch
from   coriolis.helpers    import loadUserSettings, setTraceLevel, overlay, trace, l, u, n
loadUserSettings()
from   coriolis            import plugins
from   coriolis.plugins.block.block          import Block
from   coriolis.plugins.block.configuration  import IoPin, GaugeConf
from   coriolis.plugins.block.spares         import Spares
from   coriolis.plugins.chip.configuration   import ChipConf
from   coriolis.plugins.chip.chip            import Chip
from   pdks.gf180mcu.core2chip.gf180mcu      import CoreToChip

af      = CRL.AllianceFramework.get()
variant = 'full'


def scriptMain ( **kw ):
    """The mandatory function to be called by Coriolis CGT/Unicorn."""

    global af, variant
    loadOpenROAD = False
    rvalue       = True
    gaugeName    = None
    with overlay.CfgCache(priority=Cfg.Parameter.Priority.UserFile) as cfg:
        cfg.misc.verboseLevel1    = True
        cfg.misc.verboseLevel2    = True
        cfg.misc.logMode          = False
        cfg.anabatic.routingGauge = None   # Trigger disk loading.
        gaugeName = cfg.anabatic.routingGauge
    try:
        designName = f'cvfpu_{variant}_synth'
        #setTraceLevel( 540 )
        #Breakpoint.setStopLevel( 99 )
        cell, editor = plugins.kwParseMain( **kw )
        cell = CRL.Blif.load( designName )
        if editor:
            editor.setCell( cell ) 
            editor.setDbuMode( DbU.StringModePhysical )
        vspace     = 30
        hspace     = 100
        ioPadsSpec = [ ]
        ioPinsSpec = [ (IoPin.WEST |IoPin.A_BEGIN, 'hart_id_i[{}]'   ,     vspace   , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'operands_i[{}]'  ,     vspace+2 , vspace, range(0,192))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'pace_param_i[{}]',   4*hspace   ,      1, range(0,2080))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'rnd_mode_i[{}]'  ,     hspace   , hspace, range(0,  3))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'op_i[{}]'        ,   5*hspace   , hspace, range(0,  5))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'op_mod_i'        ,  12*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'src_fmt_i[{}]'   ,  14*hspace   , hspace, range(0,  4))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'dst_fmt_i[{}]'   ,  20*hspace   , hspace, range(0,  4))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'int_fmt_i[{}]'   ,  26*hspace   , hspace, range(0,  2))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'vectorial_op_i'  ,  30*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'simd_mask_i[{}]' ,  32*hspace   , hspace, range(0,  8))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'pace_mode_i[{}]' ,  42*hspace   , hspace, range(0,  5))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'tag_i'           ,  50*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'in_valid_i'      ,  51*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'out_ready_i'     ,  52*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'flush_i'         ,  53*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'in_ready_o'      ,  54*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'status_o[{}]'    ,  55*hspace   , hspace, range(0,  5))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'tag_o'           ,  62*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'out_valid_o'     ,  63*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'busy_o'          ,  64*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'clk_i'           ,  70*hspace   , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'rst_ni'          ,  71*hspace   , 0, 1)
                     , (IoPin.EAST |IoPin.A_BEGIN, 'result_o[{}]'    ,     vspace+2 , vspace, range(0,64))
                     ]
        conf = ChipConf( cell, ioPins=ioPinsSpec, ioPads=ioPadsSpec ) 
        conf.cfg.ioPinsInTracks              = True
        conf.cfg.tramontana.mergeSupplies    = True
        conf.cfg.etesian.bloat               = 'disabled'
        conf.cfg.etesian.densityVariation    = 0.05
        conf.cfg.etesian.aspectRatio         = 1.0
       #conf.cfg.etesian.spaceMargin         = 0.10
       #conf.cfg.anabatic.searchHalo         = 2
       # 'PrePlaced' / 'Uniform' / 'Targeted' / 'Disabled'
        conf.cfg.etesian.densificationMode                = 'Uniform'
        conf.cfg.etesian.densificationTargetDensity       = 1.0
        conf.cfg.etesian.densificationMaxFactor           = 5.0
        conf.cfg.etesian.densificationNbRampSteps         = 1
        conf.cfg.etesian.densificationTargetedStrength    = 0.5
        conf.cfg.etesian.densificationKeepThroughDetailed = True
        conf.cfg.anabatic.gcellAspectRatio   = 1.5
        conf.cfg.anabatic.globalIterations   = 15
        conf.cfg.katana.hTracksReservedLocal = 11
        conf.cfg.katana.vTracksReservedLocal = 12
        conf.cfg.katana.hTracksReservedMin   = 10
        conf.cfg.katana.vTracksReservedMin   = 10
        conf.cfg.katana.trackFill            = 0
        conf.cfg.katana.runRealignStage      = False
        conf.cfg.block.spareSide             = 16*conf.sliceHeight
        #conf.cfg.block.upperEastWestPins     = True
        conf.cfg.chip.padCoreSide            = 'North'
        conf.editor              = editor
        conf.ioPinsInTracks      = True
        conf.useSpares           = True
        conf.useHFNS             = True
        conf.bColumns            = 2
        conf.bRows               = 2
        conf.chipName            = 'chip'
        conf.coreToChipClass     = CoreToChip
       #conf.coreSize            = conf.computeCoreSize(   98*conf.sliceHeight, 1.0 )
        conf.coreSize            = conf.computeCoreSize( 1300*conf.sliceHeight, 2.0 )
        conf.chipSize            = ( u( 8*85 + 2*270.0), u( 8*85 + 2*300.0) )
        conf.useHTree( 'clk_i', Spares.HEAVY_LEAF_LOAD )
       #conf.useHTree( 'resetn' )
        blockBuilder = Block( conf )
        rvalue = blockBuilder.doPnR()
        blockBuilder.save()
    except Exception as e:
        catch( e )
        rvalue = False
    sys.stdout.flush()
    sys.stderr.flush()
    return rvalue


if __name__ == '__main__':
    rvalue = scriptMain()
    shellRValue = 0 if rvalue else 1
    sys.exit( shellRValue )
