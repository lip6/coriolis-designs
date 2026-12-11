`include "top_4data.v"
`include "fifo_in.v"
`include "fifo_out.v"
`include "dot_product_wrapper.v"
`include "dot_product_mac.v"
`include "dot_product_pipe.v"
`include "dot_product_comb.v"
`include "multiply.v"
`include "mul.v"
`include "mac.v"
module dot_product #
(
    parameter Nbits  = 4,
    parameter Ndata  = 4,
    parameter Nout   = 2*Nbits + $clog2(Ndata),
    parameter Nlines = 16
)
(
    input  wire clk,
    input  wire resetn,

    input  wire [14:0] din,
    output wire [12:0] dout
);

wire start;
wire [1:0] mode;
wire [1:0] exec_mode;
wire valid_in;
wire fill_mode;
wire [7:0] fill_in;

wire done;
wire valid_out;
wire exec_valid_out;
wire [Nout-1:0] outdata;

// din mapping
assign start     = din[0];
assign mode      = din[2:1];
assign exec_mode = din[4:3];
assign valid_in  = din[5];
assign fill_mode = din[6];
assign fill_in   = din[14:7];

// dout mapping
assign dout[0]    = done;
assign dout[1]    = valid_out;
assign dout[2]    = exec_valid_out;
assign dout[12:3] = outdata;

top_4data #(
    .Nbits(Nbits),
    .Ndata(Ndata),
    .Nout(Nout),
    .Nlines(Nlines)
) u_top_4data (
    .clk(clk),
    .resetn(resetn),

    .start(start),
    .mode(mode),
    .exec_mode(exec_mode),

    .valid_in(valid_in),
    .fill_mode(fill_mode),
    .fill_in(fill_in),

    .done(done),
    .valid_out(valid_out),
    .exec_valid_out(exec_valid_out),
    .outdata(outdata)
);

endmodule
