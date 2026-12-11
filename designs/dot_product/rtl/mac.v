module mac #
(
    parameter Nbits = 4,
    parameter ACC_BITS = 2*Nbits + 2   // accumulation de 4 produits max
)
(
    input  wire                clk,
    input  wire                reset,
    input  wire [Nbits-1:0]    multiplier,
    input  wire [Nbits-1:0]    multiplicand,
    input  wire clear,
    output reg  [ACC_BITS-1:0] accumulator_out
);

wire [2*Nbits-1:0] partial_product;

mul #(
    .Nbits(Nbits)
) u_mult (
    .multiplier_u   (multiplier),
    .multiplicand_u (multiplicand),
    .mult_out_u     (partial_product)
);

always @(posedge clk) begin
    if (reset || clear)
        accumulator_out <= 0;
    else if ((accumulator_out + partial_product) < accumulator_out)
        accumulator_out <= {ACC_BITS{1'b1}}; // saturation
    else
        accumulator_out <= accumulator_out + partial_product;
end

endmodule
