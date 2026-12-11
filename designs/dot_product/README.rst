Dot product
=============

The objective is to use three kinds of dot product:

* a fully combinational that outputs the result in one clock cycle,
* a sequential version that uses only one mac,
* a pipelined version with 8 stages of pipeline.
  
Beside the three dot products execution modes, there are two other modes that are used to prepare the execution and gather the ouputs:

* fill mode: that is a fifo_in that fill A and B (primary dot product inputs) with 16 elements
* dump mode: it dumps the RAM that is used to store the 16 results.

*Refer to the testbench for more information*

In the rtl directory, there are the testbenches (prefixed by tb\_), the main one (tb_dot_product.v) and the others for unitary tests.

To run the simulation with Icarus Verilog:

``iverilog -o test tb_project_1.v  project_1.v``

``vvp test``
