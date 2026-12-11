module tb_top;

localparam Nbits  = 4;
localparam Ndata  = 4;
localparam Nout   = 10;
localparam Nlines = 16;

localparam MODE_FILL_IN  = 2'd0;
localparam MODE_EXECUTE  = 2'd1;
localparam MODE_FILL_OUT = 2'd2;

localparam EXEC_COMB = 2'd0;
localparam EXEC_PIPE = 2'd1;
localparam EXEC_MAC  = 2'd2;
localparam EXEC_MAC_ALT  = 2'd3;

reg clk = 0;
always #2 clk = ~clk;

reg resetn;
reg start;
reg [1:0] mode;
reg [1:0] exec_mode;
reg valid_in;
reg fill_mode;
reg [7:0] fill_in;
wire exec_valid_out;
wire done;
wire valid_out;
wire [Nout-1:0] outdata;

reg [15:0] A_ref [0:Nlines-1];
reg [15:0] B_ref [0:Nlines-1];
reg [Nout-1:0] EXP [0:Nlines-1];
reg [Nout-1:0] GOT [0:Nlines-1];

integer i;
integer r;
integer out_idx;
integer errors;

reg [31:0] cycle_counter;
reg clear_counter;
wire [14:0] din;
wire [12:0] dout;


assign din[0]    = start;
assign din[2:1]  = mode;
assign din[4:3]  = exec_mode;
assign din[5]    = valid_in;
assign din[6]    = fill_mode;
assign din[14:7] = fill_in;


assign done           = dout[0];
assign valid_out      = dout[1];
assign exec_valid_out = dout[2];
assign outdata        = dout[12:3];


// To remove for simulation after P&R 
dot_product #(
    .Nbits(Nbits),
    .Ndata(Ndata),
    .Nout(Nout),
    .Nlines(Nlines)
// dot_product ( // after P&R remove parameters
) dut (
    .clk(clk),
    .resetn(resetn),
    .din(din),
    .dout(dout)
);

always @(posedge clk)
begin
    if (!resetn || clear_counter)
        cycle_counter <= 0;
    else
        cycle_counter <= cycle_counter + 1;
end

initial begin
    A_ref[0] = {4'd1,4'd2,4'd3,4'd4};
    B_ref[0] = {4'd1,4'd1,4'd1,4'd1};
    EXP[0] = 10'd10;

    A_ref[1] = {4'd8,4'd7,4'd6,4'd5};
    B_ref[1] = {4'd1,4'd1,4'd1,4'd1};
    EXP[1] = 10'd26;

    A_ref[2] = {4'd1,4'd2,4'd3,4'd4};
    B_ref[2] = {4'd8,4'd7,4'd6,4'd5};
    EXP[2] = 10'd60;

    A_ref[3] = {4'd15,4'd15,4'd15,4'd15};
    B_ref[3] = {4'd1,4'd1,4'd1,4'd1};
    EXP[3] = 10'd60;

    A_ref[4] = {4'd4,4'd4,4'd4,4'd4};
    B_ref[4] = {4'd2,4'd2,4'd2,4'd2};
    EXP[4] = 10'd32;

    A_ref[5] = {4'd5,4'd5,4'd5,4'd5};
    B_ref[5] = {4'd3,4'd3,4'd3,4'd3};
    EXP[5] = 10'd60;

    A_ref[6] = {4'd9,4'd8,4'd7,4'd6};
    B_ref[6] = {4'd1,4'd2,4'd3,4'd4};
    EXP[6] = 10'd70;

    A_ref[7] = {4'd0,4'd2,4'd2,4'd3};
    B_ref[7] = {4'd7,4'd6,4'd5,4'd4};
    EXP[7] = 10'd34;

    A_ref[8] = {4'd1,4'd2,4'd3,4'd4};
    B_ref[8] = {4'd1,4'd1,4'd1,4'd1};
    EXP[8] = 10'd10;

    A_ref[9] = {4'd8,4'd7,4'd6,4'd5};
    B_ref[9] = {4'd1,4'd1,4'd1,4'd1};
    EXP[9] = 10'd26;

    A_ref[10] = {4'd1,4'd2,4'd3,4'd4};
    B_ref[10] = {4'd8,4'd7,4'd6,4'd5};
    EXP[10] = 10'd60;

    A_ref[11] = {4'd15,4'd15,4'd15,4'd15};
    B_ref[11] = {4'd1,4'd1,4'd1,4'd1};
    EXP[11] = 10'd60;

    A_ref[12] = {4'd4,4'd4,4'd4,4'd4};
    B_ref[12] = {4'd2,4'd2,4'd2,4'd2};
    EXP[12] = 10'd32;

    A_ref[13] = {4'd5,4'd5,4'd5,4'd5};
    B_ref[13] = {4'd3,4'd3,4'd3,4'd3};
    EXP[13] = 10'd60;

    A_ref[14] = {4'd9,4'd8,4'd7,4'd6};
    B_ref[14] = {4'd1,4'd2,4'd3,4'd4};
    EXP[14] = 10'd70;

    A_ref[15] = {4'd0,4'd2,4'd2,4'd3};
    B_ref[15] = {4'd7,4'd6,4'd5,4'd4};
    EXP[15] = 10'd34;

end

initial begin
    $dumpfile("tb_top.vcd");
    $dumpvars(0, tb_top);

    resetn = 0;
    start = 0;
    mode = MODE_FILL_IN;
    exec_mode = EXEC_COMB;
    valid_in = 0;
    fill_mode = 0;
    fill_in = 0;
    out_idx = 0;
    errors = 0;
    clear_counter = 1;

    repeat(2) @(posedge clk);
    resetn = 1;

    // ================= FILL B =================
    $display("\n================ FILL B ================");

    @(negedge clk);
    mode = MODE_FILL_IN;
    fill_mode = 0;
    start = 1;

    @(negedge clk);
    start = 0;
    valid_in = 1;

    for (r = 0; r < Nlines; r = r + 1) begin
        fill_in = B_ref[r][15:8]; @(negedge clk);
        fill_in = B_ref[r][7:0];  @(negedge clk);
    end

    valid_in = 0;
    wait(done);
    @(posedge clk);

    // ================= FILL A =================
    $display("================ FILL A ================");

    @(negedge clk);
    mode = MODE_FILL_IN;
    fill_mode = 1;
    start = 1;

    @(negedge clk);
    start = 0;
    valid_in = 1;

    for (r = 0; r <  Nlines; r = r + 1) begin
        fill_in = A_ref[r][15:8]; @(negedge clk);
        fill_in = A_ref[r][7:0];  @(negedge clk);
    end

    valid_in = 0;
    wait(done);
    @(posedge clk);

    // ================= COMB =================
    $display("================ EXECUTE : COMB ================");

    clear_counter = 1;
    @(negedge clk);
    mode = MODE_EXECUTE;
    exec_mode = EXEC_COMB;
    start = 1;

    @(negedge clk);
    start = 0;
    clear_counter = 0;

    wait(done);
    $display("COMB cycles = %0d", cycle_counter);
    @(posedge clk);

    $display("================ DUMP : COMB ================");
    out_idx = 0;

    @(negedge clk);
    mode = MODE_FILL_OUT;
    start = 1;

    @(negedge clk);
    start = 0;

    wait(done);
    @(posedge clk);

    for (i = 0; i <  Nlines; i = i + 1) begin
        $display("COMB OUT[%0d] attendu=%0d obtenu=%0d", i, EXP[i], GOT[i]);
        if (GOT[i] !== EXP[i]) errors = errors + 1;
    end

    // ================= PIPE =================
    $display("================ EXECUTE : PIPE ================");

    clear_counter = 1;
    @(negedge clk);
    mode = MODE_EXECUTE;
    exec_mode = EXEC_PIPE;
    start = 1;

    @(negedge clk);
    start = 0;
    clear_counter = 0;

    wait(done);
    $display("PIPE cycles = %0d", cycle_counter);
    @(posedge clk);

    $display("================ DUMP : PIPE ================");
    out_idx = 0;

    @(negedge clk);
    mode = MODE_FILL_OUT;
    start = 1;

    @(negedge clk);
    start = 0;

    wait(done);
    @(posedge clk);

    for (i = 0; i <  Nlines; i = i + 1) begin
        $display("PIPE OUT[%0d] attendu=%0d obtenu=%0d", i, EXP[i], GOT[i]);
        if (GOT[i] !== EXP[i]) errors = errors + 1;
    end

    // ================= MAC =================
    $display("================ EXECUTE : MAC ================");

    clear_counter = 1;
    @(negedge clk);
    mode = MODE_EXECUTE;
    exec_mode = EXEC_MAC;
    start = 1;

    @(negedge clk);
    start = 0;
    clear_counter = 0;

    wait(done);
    $display("MAC cycles = %0d", cycle_counter);
    @(posedge clk);

    $display("================ DUMP : MAC ================");
    out_idx = 0;

    @(negedge clk);
    mode = MODE_FILL_OUT;
    start = 1;

    @(negedge clk);
    start = 0;

    wait(done);
    @(posedge clk);

    for (i = 0; i <  Nlines; i = i + 1) begin
        $display("MAC OUT[%0d] attendu=%0d obtenu=%0d", i, EXP[i], GOT[i]);
        if (GOT[i] !== EXP[i]) errors = errors + 1;
    end
// ================= IDLE =================
    $display("================ MODE IDLE ================");

    clear_counter = 1;

    @(negedge clk);
    mode = 2'd3;
    start = 1;

    @(negedge clk);
    start = 0;
    clear_counter = 0;

    repeat(20) @(posedge clk);

    $display("IDLE cycles observed = %0d", cycle_counter);

    if (done)
    begin
        $display("ERROR: done asserted in IDLE mode");
        errors = errors + 1;
    end

    if (valid_out)
    begin
        $display("ERROR: valid_out asserted in IDLE mode");
        errors = errors + 1;
    end

    if (exec_valid_out)
    begin
        $display("ERROR: exec_valid_out asserted in IDLE mode");
        errors = errors + 1;
    end

    if (!done && !valid_out && !exec_valid_out)
        $display("IDLE PASS");
    if (errors == 0)
        $display("\nTB_TOP PASS");
    else
        $display("\nTB_TOP FAIL : %0d erreur(s)", errors);

    repeat(5) @(posedge clk);
    $finish;
end

always @(posedge clk) begin
    if (valid_out) begin
        GOT[out_idx] <= outdata;
        $display("%0t : DUMP data[%0d] = %0d", $time, out_idx, outdata);
        out_idx = out_idx + 1;
    end
end
always @(posedge clk)
begin
    if (mode == MODE_EXECUTE)
    begin
        case (exec_mode)

            EXEC_COMB:
                $display("cycle=%0d COMB valid_out=%0b",
                         cycle_counter, exec_valid_out);

            EXEC_PIPE:
                $display("cycle=%0d PIPE valid_out=%0b",
                         cycle_counter, exec_valid_out);

            EXEC_MAC:
                $display("cycle=%0d MAC valid_out=%0b",
                         cycle_counter, exec_valid_out);
            EXEC_MAC_ALT:
                $display("cycle=%0d MAC valid_out=%0b",
                         cycle_counter, exec_valid_out);

        endcase
    end
end
endmodule
