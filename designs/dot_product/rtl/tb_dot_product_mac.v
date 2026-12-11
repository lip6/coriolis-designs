module tb_dot_product_mac;

localparam Nbits    = 4;
localparam Ndata    = 8;
localparam OUT_BITS = 2*Nbits + $clog2(Ndata);

reg clk = 0;
always #2 clk = ~clk;

reg reset;
reg valid_in;

reg [31:0] A;
reg [31:0] B;

wire valid_out;
wire [OUT_BITS-1:0] out;
wire ready_in;

integer addr;

dot_product_mac #(
    .Nbits(Nbits),
    .Ndata(Ndata)
) dut (
    .A(A),
    .B(B),
    .clk(clk),
    .reset(reset),
    .valid_in(valid_in),
    .valid_out(valid_out),
      .ready_in(ready_in),
    .out(out)
);

reg [31:0] ram_A [0:15];
reg [31:0] ram_B [0:15];

initial begin
    $dumpfile("dump_dot_product_mac.vcd");
    $dumpvars(0,tb_dot_product_mac);

    ram_A[0] = {4'd2,4'd3,4'd2,4'd1,4'd2,4'd3,4'd2,4'd1};
    ram_B[0] = {4'd1,4'd4,4'd5,4'd6,4'd1,4'd4,4'd5,4'd6};

    ram_A[1] = {4'd1,4'd15,4'd15,4'd15,4'd1,4'd15,4'd15,4'd15};
    ram_B[1] = {4'd1,4'd15,4'd15,4'd15,4'd1,4'd15,4'd15,4'd15};

    ram_A[2] = {4'd1,4'd2,4'd3,4'd4,4'd5,4'd6,4'd7,4'd8};
    ram_B[2] = {4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1};

    ram_A[3] = {4'd8,4'd7,4'd6,4'd5,4'd4,4'd3,4'd2,4'd1};
    ram_B[3] = {4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1,4'd1};

    ram_A[4] = {4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4};
    ram_B[4] = {4'd2,4'd2,4'd2,4'd2,4'd2,4'd2,4'd2,4'd2};

    ram_A[5] = {4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5};
    ram_B[5] = {4'd3,4'd3,4'd3,4'd3,4'd3,4'd3,4'd3,4'd3};

    ram_A[6] = {4'd6,4'd6,4'd6,4'd6,4'd6,4'd6,4'd6,4'd6};
    ram_B[6] = {4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4,4'd4};

    ram_A[7] = {4'd7,4'd7,4'd7,4'd7,4'd7,4'd7,4'd7,4'd7};
    ram_B[7] = {4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5,4'd5};

    ram_A[8] = {4'd8,4'd8,4'd8,4'd8,4'd8,4'd8,4'd8,4'd8};
    ram_B[8] = {4'd6,4'd6,4'd6,4'd6,4'd6,4'd6,4'd6,4'd6};

    ram_A[9]  = 32'h99999999;
    ram_A[10] = 32'hAAAAAAAA;
    ram_A[11] = 32'hBBBBBBBB;
    ram_A[12] = 32'hCCCCCCCC;
    ram_A[13] = 32'hDDDDDDDD;
    ram_A[14] = 32'hEEEEEEEE;
    ram_A[15] = 32'hFFFFFFFF;

    ram_B[9]  = 32'h11111111;
    ram_B[10] = 32'h11111111;
    ram_B[11] = 32'h11111111;
    ram_B[12] = 32'h11111111;
    ram_B[13] = 32'h11111111;
    ram_B[14] = 32'h11111111;
    ram_B[15] = 32'h11111111;

    reset    = 1;
    valid_in = 0;
    A        = 0;
    B        = 0;

    repeat(2) @(posedge clk);
    reset = 0;

    for(addr=0; addr<16; addr=addr+1) begin
        @(negedge clk);
        A = ram_A[addr];
        B = ram_B[addr];
        valid_in = 1;

        @(negedge clk);
        valid_in = 0;

        while(valid_out == 0)
            @(posedge clk);

        $display(
            "t=%0t addr=%0d A=%h B=%h out=%0d",
            $time, addr, A, B, out
        );

        @(posedge clk);
    end

    $display("Test Complete");
    $finish;
end

always @(posedge clk) begin
    if(valid_out)
        $display("valid_out @ t=%0t out=%0d", $time, out);
end

endmodule
