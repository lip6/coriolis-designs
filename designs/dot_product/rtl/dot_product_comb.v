module dot_product_comb #
(
  parameter Nbits = 4,
  parameter Ndata = 4,
  parameter OUTbits = 2*Nbits + $clog2(Ndata)
)(
  input  wire [Ndata*Nbits-1:0] A,
  input  wire [Ndata*Nbits-1:0] B,
  input  wire                    valid_in,
  output wire                    valid_out,
  output wire ready_in,
  output wire [OUTbits-1:0] out
);

  wire [Ndata*2*Nbits-1:0] C;


  multiply #(
    .Nbits (Nbits),
    .Ndata (Ndata)
  ) multiply_inst (
    .multiplier   (A),
    .multiplicand (B),
    .mult_out     (C)
  );

assign out =
    {{(OUTbits-2*Nbits){1'b0}}, C[7:0]}  +
    {{(OUTbits-2*Nbits){1'b0}}, C[15:8]} +
    {{(OUTbits-2*Nbits){1'b0}}, C[23:16]} +
    {{(OUTbits-2*Nbits){1'b0}}, C[31:24]};
  assign valid_out = valid_in;
  assign ready_in  = 1'b1;


endmodule
