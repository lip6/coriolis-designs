
module dot_product_mac #
(
    parameter Nbits = 4,
    parameter Ndata = 4
)(
    input  wire [Ndata*Nbits-1:0] A,
    input  wire [Ndata*Nbits-1:0] B,

    input  wire                   clk,
    input  wire                   reset,

    input  wire                   valid_in,
    output reg                    valid_out,
    output wire ready_in,

    output wire [2*Nbits+$clog2(Ndata)-1:0] out
);

localparam ACC_BITS = 2*Nbits + $clog2(Ndata);

reg [Ndata*Nbits-1:0] A_tmp;
reg [Ndata*Nbits-1:0] B_tmp;

reg [Nbits-1:0] multiplier;
reg [Nbits-1:0] multiplicand;

reg clear;

reg [3:0] count;

mac #(
    .Nbits(Nbits),
    .ACC_BITS(ACC_BITS)
) mac_inst (
    .clk(clk),
    .reset(reset),
    .clear(clear),
    .multiplier(multiplier),
    .multiplicand(multiplicand),
    .accumulator_out(out)
);

always @(posedge clk)
begin
    if (reset)
    begin
        A_tmp        <= 0;
        B_tmp        <= 0;

        multiplier   <= 0;
        multiplicand <= 0;

        clear        <= 0;
        count        <= 0;

        valid_out    <= 0;
    end
    else
    begin
        valid_out <= 0;
        clear     <= 0;

        if (valid_in)
        begin
            A_tmp <= A;
            B_tmp <= B;

            multiplier   <= 0;
            multiplicand <= 0;

            clear <= 1;

            count <= Ndata + 1;
        end

        else if (count > 1)
        begin
            multiplier   <= A_tmp[Nbits-1:0];
            multiplicand <= B_tmp[Nbits-1:0];

            A_tmp <= A_tmp >> Nbits;
            B_tmp <= B_tmp >> Nbits;

            count <= count - 1;
        end

        else if (count == 1)
        begin
            count <= 0;
            valid_out <= 1;
        end
    end
end
assign ready_in = (count == 0);
endmodule
