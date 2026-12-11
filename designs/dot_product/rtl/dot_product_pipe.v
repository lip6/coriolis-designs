
module dot_product_pipe #
(
    parameter Nbits    = 4,
    parameter ACC_BITS = 2*Nbits + 2   // somme de 4 produits
)
(
    input  wire                clk,
    input  wire                reset,

    input  wire [4*Nbits-1:0]  A,
    input  wire [4*Nbits-1:0]  B,

    input  wire                valid_in,
    output wire                valid_out,
    output wire ready_in,

    output wire [ACC_BITS-1:0] out
);

//====================================================
// Delays
//====================================================

reg [4*Nbits-1:0] A_d1, A_d2, A_d3;
reg [4*Nbits-1:0] B_d1, B_d2, B_d3;

reg valid_d1;
reg valid_d2;
reg valid_d3;
reg valid_d4;

always @(posedge clk)
begin
    if (reset)
    begin
        A_d1 <= 0;
        A_d2 <= 0;
        A_d3 <= 0;

        B_d1 <= 0;
        B_d2 <= 0;
        B_d3 <= 0;

        valid_d1 <= 0;
        valid_d2 <= 0;
        valid_d3 <= 0;
        valid_d4 <= 0;
    end
    else
    begin
        A_d1 <= A;
        A_d2 <= A_d1;
        A_d3 <= A_d2;

        B_d1 <= B;
        B_d2 <= B_d1;
        B_d3 <= B_d2;

        valid_d1 <= valid_in;
        valid_d2 <= valid_d1;
        valid_d3 <= valid_d2;
        valid_d4 <= valid_d3;
    end
end

//====================================================
// Products
//====================================================

wire [2*Nbits-1:0] product_0;
wire [2*Nbits-1:0] product_1;
wire [2*Nbits-1:0] product_2;
wire [2*Nbits-1:0] product_3;

//====================================================
// Accumulator stages
//====================================================

reg [ACC_BITS-1:0] acc_stage0;
reg [ACC_BITS-1:0] acc_stage1;
reg [ACC_BITS-1:0] acc_stage2;
reg [ACC_BITS-1:0] acc_stage3;

//====================================================
// MUL 0
//====================================================

mul #(
    .Nbits(Nbits)
) u_mul_0 (
    .multiplier_u   (A[3:0]),
    .multiplicand_u (B[3:0]),
    .mult_out_u     (product_0)
);

always @(posedge clk)
begin
    if (reset)
        acc_stage0 <= 0;
    else
        acc_stage0 <= product_0;
end

//====================================================
// MUL 1
//====================================================

mul #(
    .Nbits(Nbits)
) u_mul_1 (
    .multiplier_u   (A_d1[7:4]),
    .multiplicand_u (B_d1[7:4]),
    .mult_out_u     (product_1)
);

always @(posedge clk)
begin
    if (reset)
        acc_stage1 <= 0;
    else
        acc_stage1 <= acc_stage0 + product_1;
end

//====================================================
// MUL 2
//====================================================

mul #(
    .Nbits(Nbits)
) u_mul_2 (
    .multiplier_u   (A_d2[11:8]),
    .multiplicand_u (B_d2[11:8]),
    .mult_out_u     (product_2)
);

always @(posedge clk)
begin
    if (reset)
        acc_stage2 <= 0;
    else
        acc_stage2 <= acc_stage1 + product_2;
end

//====================================================
// MUL 3
//====================================================

mul #(
    .Nbits(Nbits)
) u_mul_3 (
    .multiplier_u   (A_d3[15:12]),
    .multiplicand_u (B_d3[15:12]),
    .mult_out_u     (product_3)
);

always @(posedge clk)
begin
    if (reset)
        acc_stage3 <= 0;

    else if ((acc_stage2 + product_3) < acc_stage2)
        acc_stage3 <= {ACC_BITS{1'b1}};

    else
        acc_stage3 <= acc_stage2 + product_3;
end

assign out       = acc_stage3;
assign valid_out = valid_d4;
assign ready_in  = 1'b1;

endmodule
