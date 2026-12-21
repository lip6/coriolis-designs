#!/usr/bin/env python3

import sys
import os
import traceback
from   coriolis            import Cfg, CRL
from   coriolis.Hurricane  import DbU, Breakpoint
from   coriolis.helpers.io import ErrorMessage, WarningMessage, catch
from   coriolis.helpers    import loadUserSettings, setTraceLevel, overlay, trace, l, u, n
from   coriolis            import plugins
from   coriolis.plugins.sram.sram_mock import MockSRAM

af = CRL.AllianceFramework.get()


def scriptMain ( **kw ):

    """The mandatory function to be called by Coriolis CGT/Unicorn."""
    global af
    rvalue = True
    with overlay.CfgCache(priority=Cfg.Parameter.Priority.UserFile) as cfg:
        cfg.misc.catchCore              = False
        cfg.misc.info                   = False
        cfg.misc.paranoid               = False
        cfg.misc.bug                    = False
        cfg.misc.logMode                = True
        cfg.misc.verboseLevel1          = True
        cfg.misc.verboseLevel2          = True
        cfg.misc.minTraceLevel          = 16000
        cfg.misc.maxTraceLevel          = 17000

    try:
        #setTraceLevel( 540 )
        #Breakpoint.setStopLevel( 100 )
        srams = []
        # SRAM [0] gen_sram[0].data_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[0].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 128
                    , beWidth         = 16
                    , folds           = 2
                    ))
        # SRAM [1] gen_sram[0].tag_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[0].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [2] gen_sram[1].data_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[1].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 128
                    , beWidth         = 16
                    , folds           = 2
                    ))
        # SRAM [3] gen_sram[1].tag_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[1].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [4] gen_sram[2].data_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[2].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 16
                    , folds           = 4
                    ))
        # SRAM [5] gen_sram[3].data_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[3].data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 128
                    , beWidth         = 16
                    , folds           = 2
                    ))
        # SRAM [6] gen_sram[3].tag_sram
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_cva6_icache.gen_sram[3].tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 5
                    , folds           = 4
                    ))
        # SRAM [7] gen_data_banks[0]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_data_banks[0].i_data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 512
                    , beWidth         = 64
                    , folds           = 1
                    ))
        # SRAM [8] gen_data_banks[1]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_data_banks[1].i_data_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 512
                    , beWidth         = 64
                    , folds           = 1
                    ))
        # SRAM [9] gen_tags_srams[0]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[0].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [10] gen_tags_srams[1]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[1].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [11] gen_tags_srams[2]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[2].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [12] gen_tags_srams[3]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[3].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [13] gen_tags_srams[4]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[4].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [14] gen_tags_srams[5]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[5].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [15] gen_tags_srams[6]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[6].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        # SRAM [16] gen_tags_srams[7]
        srams.append( MockSRAM( '\\tc_sram_blackbox$cva6.gen_cache_wt.i_cache_subsystem.i_wt_dcache.i_wt_dcache_mem.gen_tag_srams[7].i_tag_sram.genblk1.data_sram.i_tc_sram.i_tc_sram_blackbox'
                    , clockName       = 'clk_i'
                    , resetName       = 'rst_ni'
                    , inputBusName    = 'wdata_i'
                    , outputBusName   = 'rdata_o'
                    , addressBusName  = 'addr_i'
                    , writeEnableName = 'we_i'
                    , outputEnableName= 'req_i'
                    , beBusName       = 'be_i'
                    , words           = 256
                    , width           = 45
                    , beWidth         = 6
                    , folds           = 4
                    ))
        for sram in srams:
            sram.generate()
        af.wrapLibrary( srams[0].library, CRL.AllianceFramework.AppendLibrary ) 

        cell, editor = plugins.kwParseMain( **kw )
        if editor:
            editor.setDbuMode( DbU.StringModePhysical )
            for i in range(len(srams)):
                editor.setCell( srams[i].cell ) 
                if editor: editor.fit()
                Breakpoint.stop( 0, f'SRAM [{i}]' )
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
