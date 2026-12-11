module tb_fifo_out;

localparam Nbits  = 11;
localparam Nlines = 8;

reg clk = 0;
always #2 clk = ~clk;

reg resetn;
reg start;

reg [Nbits-1:0] DATA [0:Nlines-1];
reg [Nbits-1:0] EXP  [0:Nlines-1];

wire             valid_out;
wire             done;
wire [Nbits-1:0] outdata;

integer i;
integer idx;
integer errors;

fifo_out #(
    .Nbits  (Nbits),
    .Nlines (Nlines)
) dut (
    .clk       (clk),
    .resetn    (resetn),
    .start     (start),
    .DATA      (DATA),
    .valid_out (valid_out),
    .done      (done),
    .outdata   (outdata)
);

initial
begin
    // Meme jeu de valeurs que les resultats attendus du wrapper
    EXP[0] = 11'd36;
    EXP[1] = 11'd36;
    EXP[2] = 11'd120;
    EXP[3] = 11'd120;
    EXP[4] = 11'd64;
    EXP[5] = 11'd120;
    EXP[6] = 11'd156;
    EXP[7] = 11'd56;

    for (i = 0; i < Nlines; i = i + 1)
        DATA[i] = EXP[i];
end

initial
begin
    $dumpfile("tb_fifo_out.vcd");
    $dumpvars(0, tb_fifo_out);

    resetn = 1'b0;
    start  = 1'b0;
    idx    = 0;
    errors = 0;

    repeat (2) @(posedge clk);
    resetn = 1'b1;

    @(negedge clk);
    start = 1'b1;

    @(negedge clk);
    start = 1'b0;

    wait(done);

    @(posedge clk);

    if (idx != Nlines)
    begin
        $display("ERREUR fifo_out : %0d valeurs sorties, attendu %0d", idx, Nlines);
        errors = errors + 1;
    end

    if (errors == 0)
        $display("TB_FIFO_OUT PASS");
    else
        $display("TB_FIFO_OUT FAIL : %0d erreur(s)", errors);

    repeat (2) @(posedge clk);
    $finish;
end

always @(posedge clk)
begin
    if (valid_out)
    begin
        $display("%0t : OUT[%0d] attendu=%0d obtenu=%0d",
                 $time, idx, EXP[idx], outdata);

        if (outdata !== EXP[idx])
            errors = errors + 1;

        idx = idx + 1;
    end

    if (done)
        $display("%0t : DONE", $time);
end

endmodule

