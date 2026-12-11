module tb_wrapper;
reg clk = 0;
always #5 clk = ~clk;

reg reset;
reg start;

reg [1:0] mode;

wire done;

reg [31:0] A [0:7];
reg [31:0] B [0:7];

wire [10:0] OUT [0:7];
reg [31:0]clk_counter;
reg clear;
always @(posedge clk)
	if (reset || clear)
		clk_counter <=0;
	else clk_counter<=clk_counter+1;
dot_product_wrapper dut (
    .clk(clk),
    .reset(reset),
    .start(start),
    .mode(mode),
    .A(A),
    .B(B),
    .OUT(OUT),
    .done(done)
);
integer i;

initial
begin
clear =1;
A[0] = {4'd1,4'd2,4'd3,4'd4,4'd5,4'd6,4'd7,4'd8};
B[0] = {4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1};
// attendu = 36

A[1] = {4'd8,4'd7,4'd6,4'd5,4'd4,4'd3,4'd2,4'd1};
B[1] = {4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1};
// attendu = 36

A[2] = {4'd1,4'd2,4'd3,4'd4,4'd5,4'd6,4'd7,4'd8};
B[2] = {4'd8,4'd7,4'd6,4'd5,4'd4,4'd3,4'd2,4'd1};
// attendu = 120

A[3] = {4'd15,4'd15,4'd15,4'd15,4'd15,4'd15,4'd15,4'd15};
B[3] = {4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1};
// attendu = 120

A[4] = {4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4};
B[4] = {4'd2,4'd2,4'd2,4'd2,4'd2,4'd2,4'd2,4'd2};
// attendu = 64

A[5] = {4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5};
B[5] = {4'd3,4'd3,4'd3,4'd3,4'd3,4'd3,4'd3,4'd3};
// attendu = 120

A[6] = {4'd9,4'd8,4'd7,4'd6,4'd5,4'd4,4'd3,4'd2};
B[6] = {4'd1,4'd2,4'd3,4'd4,4'd5,4'd6,4'd7,4'd8};
// attendu = 156

A[7] = {4'd0,4'd1,4'd2,4'd3,4'd4,4'd5,4'd6,4'd7};
B[7] = {4'd7,4'd6,4'd5,4'd4,4'd3,4'd2,4'd1,4'd0};
// attendu = 56
    reset = 1;
    start = 0;
    mode  = 0;

    repeat(2) @(posedge clk);

    reset = 0;
      mode = 0;

    @(negedge clk);
    start = 1;

    @(negedge clk);
    start = 0;
    clear =0;
     
    $display("cycle %d",clk_counter);
    wait(done);
    $display("COMB");
    $display("cycle %d",clk_counter);

    for(i=0;i<8;i=i+1)
        $display("OUT[%0d] = %0d",i,OUT[i]);
@(posedge clk);

    mode = 1;
    clear =1;

    @(negedge clk);
    start = 1;

    @(negedge clk);
    start = 0;
    clear =0;
    $display("cycle %d",clk_counter);

    wait(done);

    $display("PIPE");
    $display("cycle %d",clk_counter);

    for(i=0;i<8;i=i+1)
        $display("OUT[%0d] = %0d",i,OUT[i]);
@(posedge clk);

    mode = 2;
    clear =1;

    @(negedge clk);
    start = 1;

    @(negedge clk);
    start = 0;
    clear =0;
    $display("cycle %d",clk_counter);

    wait(done);

    $display("MAC");
    $display("cycle %d",clk_counter);

    for(i=0;i<8;i=i+1)

        $display("OUT[%0d] = %0d",i,OUT[i]);

   $finish;
end

initial
begin
    $dumpfile("wrapper.vcd");
    $dumpvars(0,tb_wrapper);
end

endmodule
