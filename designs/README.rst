Coriolis designs
===================

This directory contains designs made with Coriolis. Each sub-directory corresponds to a design. For each design, there is in its directory:

- a rtl directory that contains the rtl source code
- a directory for each open PDK with native library and the C4M one

For each design and PDK, dodo.py and doDesign.py files are available to reproduce Coriolis design flow.

The available designs are:

+---------------+----------------+-------------------------------------+
| Design        | Testbench      | Silicon proven                      |
+===============+================+=====================================+
| ao6800        | No             | No                                  |
+---------------+----------------+-------------------------------------+
| arlet6502     | Yes            | | IHP SG13G2 C4M (full chip)        |
|               |                | | amsOSRAM 035 (full chip and core) |
+---------------+----------------+-------------------------------------+
| picoRV32      | Yes            | No                                  |
+---------------+----------------+-------------------------------------+
| mac           | Yes            | amsOSRAM 035 (core only).           |
+---------------+----------------+-------------------------------------+
| dot product   | Yes            | amsOSRAM 035 (core only)            |
+---------------+----------------+-------------------------------------+
