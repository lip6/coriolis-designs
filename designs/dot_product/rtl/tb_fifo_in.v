module tb_fifo_in;

localparam Nbits = 4;
localparam Ndata = 8;

reg clk = 0;
always #2 clk = ~clk;

reg resetn;
reg start;
reg valid;
reg fill_mode;
reg [7:0] fill_in;

wire done;

wire [Ndata*Nbits-1:0] OUT_A [0:7];
wire [Ndata*Nbits-1:0] OUT_B [0:7];

fifo_in #(
    .Nbits(Nbits),
    .Ndata(Ndata)
) dut (
    .clk(clk),
    .resetn(resetn),
    .start(start),
    .valid(valid),
    .fill_mode(fill_mode),
    .fill_in(fill_in),
    .done(done),
    .OUT_A(OUT_A),
    .OUT_B(OUT_B)
);

integer i;

//
// Signaux pratiques pour GTKWave
//
wire [Ndata*Nbits-1:0] A0 = OUT_A[0];
wire [Ndata*Nbits-1:0] A1 = OUT_A[1];
wire [Ndata*Nbits-1:0] A2 = OUT_A[2];
wire [Ndata*Nbits-1:0] A3 = OUT_A[3];
wire [Ndata*Nbits-1:0] A4 = OUT_A[4];
wire [Ndata*Nbits-1:0] A5 = OUT_A[5];
wire [Ndata*Nbits-1:0] A6 = OUT_A[6];
wire [Ndata*Nbits-1:0] A7 = OUT_A[7];

wire [Ndata*Nbits-1:0] B0 = OUT_B[0];
wire [Ndata*Nbits-1:0] B1 = OUT_B[1];
wire [Ndata*Nbits-1:0] B2 = OUT_B[2];
wire [Ndata*Nbits-1:0] B3 = OUT_B[3];
wire [Ndata*Nbits-1:0] B4 = OUT_B[4];
wire [Ndata*Nbits-1:0] B5 = OUT_B[5];
wire [Ndata*Nbits-1:0] B6 = OUT_B[6];
wire [Ndata*Nbits-1:0] B7 = OUT_B[7];

initial
begin
    $dumpfile("tb_fifo_in.vcd");
    $dumpvars(0,tb_fifo_in);

    resetn    = 0;
    start     = 0;
    valid     = 0;
    fill_mode = 0;
    fill_in   = 0;

    repeat (2) @(posedge clk);

    resetn = 1;

    //--------------------------------------------------
    // Remplissage B
    //--------------------------------------------------
    @(negedge clk);
    fill_mode = 0;
    start     = 1;

    @(negedge clk);
    start = 0;
    valid = 1;

    for (i=0; i<32; i=i+1)
    begin
        fill_in = i;
        @(negedge clk);
    end

    valid = 0;

    wait(done);

    //--------------------------------------------------
    // Remplissage A
    //--------------------------------------------------
    @(negedge clk);
    fill_mode = 1;
    start     = 1;

    @(negedge clk);
    start = 0;
    valid = 1;

    for (i=0; i<32; i=i+1)
    begin
        fill_in = 8'h80 + i;
        @(negedge clk);
    end

    valid = 0;

    wait(done);

    repeat(5) @(posedge clk);

    $display("===== A =====");
    for (i=0;i<8;i=i+1)
        $display("A[%0d] = %h", i, OUT_A[i]);

    $display("===== B =====");
    for (i=0;i<8;i=i+1)
        $display("B[%0d] = %h", i, OUT_B[i]);

    $finish;
end

endmodule
