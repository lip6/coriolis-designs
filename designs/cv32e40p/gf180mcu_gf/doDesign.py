#!/usr/bin/env python3

import sys
import os
import traceback
from   coriolis                 import Cfg, CRL
from   coriolis.Hurricane       import DbU, Box, Transformation, Breakpoint, DataBase, Library, \
                                       Instance
from   coriolis.helpers.overlay import UpdateSession
from   coriolis.helpers.io      import ErrorMessage, WarningMessage, catch
from   coriolis.helpers         import setTraceLevel, overlay, trace, l, u, n
from   coriolis                 import plugins
from   coriolis.plugins.sram.sram_mock       import MockSRAM
from   coriolis.plugins.block.block          import Block
from   coriolis.plugins.block.configuration  import IoPin, GaugeConf
from   coriolis.plugins.block.spares         import Spares
from   coriolis.plugins.chip.configuration   import ChipConf
from   coriolis.plugins.chip.chip            import Chip
from   pdks.gf180mcu.core2chip.gf180mcu      import CoreToChip

af = CRL.AllianceFramework.get()


def scriptMain ( **kw ):
    """The mandatory function to be called by Coriolis CGT/Unicorn."""

    global af
    loadOpenROAD = False
    rvalue       = True
    gaugeName    = None
    with overlay.CfgCache(priority=Cfg.Parameter.Priority.UserFile) as cfg:
        cfg.misc.verboseLevel1    = True
        cfg.misc.verboseLevel2    = True
        cfg.misc.logMode          = True
        cfg.anabatic.routingGauge = None   # Trigger disk loading.
        gaugeName = cfg.anabatic.routingGauge
    try:
        designName = 'cv32e40p_core'
        #setTraceLevel( 540 )
        Breakpoint.setStopLevel( 99 )
        cell, editor = plugins.kwParseMain( **kw )
        cell = CRL.Blif.load( designName )
        if editor:
            editor.setCell( cell ) 
            editor.setDbuMode( DbU.StringModePhysical )
        vspace     = 5
        hspace     = 5
        ioPadsSpec = [ ]
        ioPinsSpec = [ (IoPin.WEST |IoPin.A_BEGIN, 'boot_addr_i[{}]'        ,     vspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'mtvec_addr_i[{}]'       ,  40*vspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'dm_halt_addr_i[{}]'     ,  80*vspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'dm_exception_addr_i[{}]', 120*vspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'hart_id_i[{}]'         ,  160*vspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'instr_req_o'            , 200*hspace+2  , 0, 1)
                     , (IoPin.WEST |IoPin.A_BEGIN, 'instr_gnt_i'            , 242*hspace+2  , 0, 1)
                     , (IoPin.WEST |IoPin.A_BEGIN, 'instr_rvalid_i'         , 244*hspace+2  , 0, 1)
                     , (IoPin.WEST |IoPin.A_BEGIN, 'instr_addr_o[{}]'       , 250*hspace+2  , vspace, range(0, 32))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'instr_rdata_i[{}]'      , 290*hspace+2  , vspace, range(0, 32))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'pulp_clock_en_i'        ,     hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'scan_cg_en_i'           ,   2*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_req_o'             ,   4*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_gnt_i'             ,   6*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_rvalid_i'          ,   8*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_we_o'              ,  10*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_be_o[{}]'          ,  20*vspace+2  , vspace, range(0,  4))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_addr_o[{}]'        ,  30*vspace+2  , vspace, range(0, 32))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'clk_i'                  ,  70*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'rst_ni'                 ,  72*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_wdata_o[{}]'       ,  80*vspace+2  , vspace, range(0, 32))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'data_rdata_i[{}]'       , 120*vspace+2  , vspace, range(0, 32))
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'apu_busy_o'             , 160*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'apu_req_o'              , 162*hspace+2  , 0, 1)
                     , (IoPin.NORTH|IoPin.A_BEGIN, 'apu_gnt_i'              , 164*hspace+2  , 0, 1)
                     , (IoPin.EAST |IoPin.A_BEGIN, 'apu_operands_o[{}]'     ,     vspace+2  , vspace, range(0, 96))
                     , (IoPin.EAST |IoPin.A_BEGIN, 'apu_op_o[{}]'           , 100*vspace+2  , vspace, range(0,  6))
                     , (IoPin.EAST |IoPin.A_BEGIN, 'apu_flags_o[{}]'        , 140*vspace+2  , vspace, range(0, 15))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'apu_rvalid_i'           ,     hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'apu_result_i[{}]'       ,   2*vspace+2  , vspace, range(0, 32))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'apu_flags_i[{}]'        ,  40*vspace+2  , vspace, range(0,  5))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'irq_i[{}]'              ,  80*vspace+2  , vspace, range(0, 32))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'irq_ack_o'              , 120*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'irq_id_o[{}]'           , 130*vspace+2  , vspace, range(0,  5))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'debug_req_i'            , 142*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'debug_havereset_o'      , 144*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'debug_running_o'        , 146*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'debug_halted_o'         , 148*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'fetch_enable_i'         , 150*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'core_sleep_o'           , 152*hspace+2  , 0, 1)
                     ]
        conf = ChipConf( cell, ioPins=ioPinsSpec, ioPads=ioPadsSpec ) 
        conf.cfg.ioPinsInTracks              = True
        conf.cfg.tramontana.mergeSupplies    = True
        conf.cfg.etesian.bloat               = 'disabled'
        conf.cfg.etesian.effort              = 2
        conf.cfg.etesian.densityVariation    = 0.05
        conf.cfg.etesian.aspectRatio         = 1.0 
       #conf.cfg.etesian.spaceMargin         = 0.10
       #conf.cfg.anabatic.searchHalo         = 2
       # etesian.spaceMargin is ignored if the coreSize is directly set.
       #conf.cfg.etesian.spaceMargin         = 0.10
        conf.cfg.anabatic.gcell.displayMode  = 1  # Density
        conf.cfg.anabatic.globalIterations   = 20
        conf.cfg.anabatic.lowDensity         = 0.7 
        conf.cfg.anabatic.lowUpDensity       = 0.4 
        conf.cfg.anabatic.moveUpReserve      = 1.0 
        conf.cfg.anabatic.gcellAspectRatio   = 1.2
        conf.cfg.katana.eventsLimit          = 30000000
        conf.cfg.katana.searchHalo           = 1
        conf.cfg.katana.maxFlatEdgeOverflow  = 6000
        conf.cfg.katana.hTracksReservedLocal = 16
        conf.cfg.katana.vTracksReservedLocal = 15
        conf.cfg.katana.hTracksReservedMin   = 9 
        conf.cfg.katana.vTracksReservedMin   = 8 
        conf.cfg.katana.trackFill            = 0
        conf.cfg.katana.runRealignStage      = True
        conf.cfg.block.spareSide             = 8*conf.sliceHeight
       # 'PrePlaced' / 'Uniform' / 'Targeted' / 'Disabled'
        conf.cfg.etesian.densificationMode                = 'Uniform'
        conf.cfg.etesian.densificationTargetDensity       = 1.0
        conf.cfg.etesian.densificationMaxFactor           = 5.0
        conf.cfg.etesian.densificationNbRampSteps         = 1
        conf.cfg.etesian.densificationTargetedStrength    = 0.5
        conf.cfg.etesian.densificationKeepThroughDetailed = True
        conf.cfg.katana.runRealignStage      = False
        conf.cfg.block.spareSide             = 16*conf.sliceHeight
        #conf.cfg.block.upperEastWestPins     = True
        conf.cfg.chip.padCoreSide            = 'North'
        conf.editor              = editor
        conf.ioPinsInTracks      = True
        conf.useSpares           = True
        conf.useHFNS             = False
        conf.bColumns            = 2
        conf.bRows               = 2
        conf.chipName            = 'chip'
        conf.coreToChipClass     = CoreToChip
        conf.coreSize            = conf.computeCoreSize( 250*conf.sliceHeight, 1.0 )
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
