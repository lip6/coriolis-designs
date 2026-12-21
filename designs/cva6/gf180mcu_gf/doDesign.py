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


sramsDatas = \
    [ # SRAM [0] gen_sram[0].data_sram
      { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[0].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 128
      , 'beWidth'         : 16
      , 'folds'           : 1
      }

      # SRAM [1] gen_sram[0].tag_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[0].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 1
      }

      # SRAM [2] gen_sram[1].data_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[1].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 128
      , 'beWidth'         : 16
      , 'folds'           : 1
      }

      # SRAM [3] gen_sram[1].tag_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[1].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 1
      }

      # SRAM [4] gen_sram[2].data_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[2].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 128
      , 'beWidth'         : 16
      , 'folds'           : 1
      }

      # SRAM [5] gen_sram[2].tag_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[2].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 1
      }

      # SRAM [6] gen_sram[3].data_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[3].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 128
      , 'beWidth'         : 16
      , 'folds'           : 1
      }

      # SRAM [7] gen_sram[3].tag_sram
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[3].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 1
      }

      # SRAM [8] gen_data_banks[0]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_data_banks[0].i_data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 512
      , 'beWidth'         : 64
      , 'folds'           : 1
      }

      # SRAM [9] gen_data_banks[1]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_data_banks[1].i_data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 512
      , 'beWidth'         : 64
      , 'folds'           : 1
      }

      # SRAM [10] gen_tags_srams[0]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[0].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [11] gen_tags_srams[1]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[1].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [12] gen_tags_srams[2]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[2].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [13] gen_tags_srams[3]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[3].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [14] gen_tags_srams[4]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[4].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [15] gen_tags_srams[5]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[5].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [16] gen_tags_srams[6]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[6].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }

      # SRAM [17] gen_tags_srams[7]
    , { 'blockName'       : 'tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[7].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
      , 'clockName'       : 'clk_i'
      , 'resetName'       : 'rst_ni'
      , 'inputBusName'    : 'wdata_i'
      , 'outputBusName'   : 'rdata_o'
      , 'addressBusName'  : 'addr_i'
      , 'writeEnableName' : 'we_i'
      , 'outputEnableName': 'req_i'
      , 'beBusName'       : 'be_i'
      , 'words'           : 256
      , 'width'           : 45
      , 'beWidth'         : 6
      , 'folds'           : 4
      }
    ]


def buildMockSRAMs ():
    global af, sramDatas

    srams = []
    for sramDatas in sramsDatas:
        sram = MockSRAM( sramName        =sramDatas[ 'blockName' ]
                       , clockName       =sramDatas[ 'clockName' ]
                       , resetName       =sramDatas[ 'resetName' ]
                       , inputBusName    =sramDatas[ 'inputBusName' ]
                       , outputBusName   =sramDatas[ 'outputBusName' ]
                       , addressBusName  =sramDatas[ 'addressBusName' ]
                       , writeEnableName =sramDatas[ 'writeEnableName' ]
                       , outputEnableName=sramDatas[ 'outputEnableName' ]
                       , beBusName       =sramDatas[ 'beBusName' ]
                       , words           =sramDatas[ 'words' ]
                       , width           =sramDatas[ 'width' ]
                       , beWidth         =sramDatas[ 'beWidth' ]
                       , folds           =sramDatas[ 'folds' ]
                       )
        sram.generate()
        srams.append( sram )
    af.wrapLibrary( srams[0].library, CRL.AllianceFramework.AppendLibrary ) 
    return srams


class MacroPlacement ( object ):

    def __init__ ( self, srams ):
        self.srams = srams

    def __call__ ( self, block, core ):
        print( 'MacroPlacement() called on', core )
        if not block.etesian: block.initEtesian()
        coreAb = core.getAbutmentBox()
        x = coreAb.getXMin()
        y = coreAb.getYMax()
        with UpdateSession():
            count = 0
            for sram in self.srams:
                masterCellAb = sram.cell.getAbutmentBox()
                for instance in sram.cell.getSlaveInstances():
                    if instance.getCell() != core: continue
                    if count >= 10:
                        if count == 10:
                            x = coreAb.getXMax()
                            y = coreAb.getYMin()
                        transf = Transformation( x - masterCellAb.getWidth(), y, Transformation.Orientation.ID )
                        y     += masterCellAb.getHeight()
                    else:
                        transf = Transformation( x, y - masterCellAb.getHeight(), Transformation.Orientation.ID )
                        x     += masterCellAb.getWidth()
                    instance.setTransformation( transf )
                    instance.setPlacementStatus( Instance.PlacementStatus.FIXED )
                    count += 1
            block.etesian.setPlaceArea( Box( coreAb.getXMin()
                                           , coreAb.getYMin()
                                           , coreAb.getXMax() - self.srams[17].cell.getAbutmentBox().getWidth ()
                                           , coreAb.getYMax() - self.srams[ 0].cell.getAbutmentBox().getHeight() ))
        #Breakpoint.stop( 0, 'MacroPlacement() has been run' )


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
        designName = 'cva6'
        #setTraceLevel( 540 )
        #Breakpoint.setStopLevel( 100 )
        srams = buildMockSRAMs()
        cell, editor = plugins.kwParseMain( **kw )
        cell = CRL.Blif.load( designName )
        if editor:
            editor.setCell( cell ) 
            editor.setDbuMode( DbU.StringModePhysical )
        vspace     = 10
        hspace     = 10
        ioPadsSpec = [ ]
        ioPinsSpec = [ (IoPin.SOUTH|IoPin.A_BEGIN, 'boot_addr_i[{}]'     ,     vspace+2  , vspace, range(0, 64))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_id_i[{}]'   ,  70*vspace+2  , vspace, range(0,  8))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_level_i[{}]',  80*vspace+2  , vspace, range(0,  8))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_priv_i[{}]' ,  90*vspace+2  , vspace, range(0,  2))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_ready_o'    ,  92*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_shv_i'      ,  94*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_v_i'        ,  96*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_valid_i'    ,  98*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_irq_vsid_i[{}]' , 100*vspace+2  , vspace, range(0,  6))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_kill_ack_o'     , 110*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clic_kill_req_i'     , 120*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'clk_i'               , 130*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'irq_i[{}]'           , 132*vspace+2  , vspace, range(0,  2))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'debug_req_i'         , 138*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'rst_ni'              , 140*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'time_irg_i'          , 142*hspace+2  , 0, 1)
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'hart_id_i[{}]'       , 144*vspace+2  , vspace, range(0, 64))
                     , (IoPin.SOUTH|IoPin.A_BEGIN, 'ipi_i'               , 210*hspace    , 0, 1)
                     , (IoPin.WEST |IoPin.A_BEGIN, 'cvxif_req_o[{}]'     ,     vspace+2  , vspace, range(0,449))
                     , (IoPin.WEST |IoPin.A_BEGIN, 'cvxif_resp_i[{}]'    , 452*vspace+2  , vspace, range(0,178))
                     , (IoPin.EAST |IoPin.A_BEGIN, 'noc_req_o[{}]'       ,     vspace+2  , vspace, range(0,470))
                     , (IoPin.EAST |IoPin.A_BEGIN, 'noc_resp_i[{}]'      , 480*vspace+2  , vspace, range(0,210))
                     ]
        conf = ChipConf( cell, ioPins=ioPinsSpec, ioPads=ioPadsSpec ) 
        conf.cfg.ioPinsInTracks              = True
        conf.cfg.tramontana.mergeSupplies    = True
        conf.cfg.etesian.bloat               = 'disabled'
        conf.cfg.etesian.effort              = 6
        conf.cfg.etesian.densityVariation    = 0.05
        conf.cfg.etesian.aspectRatio         = 1.0 
       #conf.cfg.etesian.spaceMargin         = 0.10
       #conf.cfg.anabatic.searchHalo         = 2
       # etesian.spaceMargin is ignored if the coreSize is directly set.
       #conf.cfg.etesian.spaceMargin         = 0.10
        conf.cfg.anabatic.gcell.displayMode  = 2  # Density
        conf.cfg.anabatic.globalIterations   = 20
        conf.cfg.anabatic.lowDensity         = 0.7 
        conf.cfg.anabatic.lowUpDensity       = 0.4 
        conf.cfg.anabatic.moveUpReserve      = 1.0 
       #conf.cfg.anabatic.gcellAspectRatio   = 1.5
        conf.cfg.katana.eventsLimit          = 30000000
        conf.cfg.katana.searchHalo           = 1
        conf.cfg.katana.maxFlatEdgeOverflow  = 6000
        conf.cfg.katana.hTracksReservedLocal = 16
        conf.cfg.katana.vTracksReservedLocal = 15
        conf.cfg.katana.hTracksReservedMin   = 9 
        conf.cfg.katana.vTracksReservedMin   = 7 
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
       #conf.coreSize            = conf.computeCoreSize(   98*conf.sliceHeight, 1.0 )
        conf.coreSize            = conf.computeCoreSize( 1100*conf.sliceHeight, 1.0 )
        conf.chipSize            = ( u( 8*85 + 2*270.0), u( 8*85 + 2*300.0) )
        conf.useHTree( 'clk_i', Spares.HEAVY_LEAF_LOAD )
       #conf.useHTree( 'resetn' )
        blockBuilder = Block( conf )
        rvalue = blockBuilder.doPnR( MacroPlacement( srams ) )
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
