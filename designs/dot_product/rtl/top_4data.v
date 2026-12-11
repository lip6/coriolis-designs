module top_4data #
(
    parameter Nbits  = 4,
    parameter Ndata  = 4,
    parameter Nout   = 2*Nbits + $clog2(Ndata),
    parameter Nlines = 16  
)
(
    input  wire clk,
    input  wire resetn,

    input  wire start,
    input  wire [1:0] mode,      
    input  wire [1:0] exec_mode,  // 0=comb, 1=pipe, 2=mac

    input  wire       valid_in,  
    input  wire       fill_mode,  // 0 -> B, 1 -> A
    input  wire [7:0] fill_in,

    output wire       done,
    output wire       valid_out,
    output wire   exec_valid_out,
    output wire [Nout-1:0] outdata
);

localparam MODE_FILL_IN  = 2'd0;
localparam MODE_EXECUTE  = 2'd1;
localparam MODE_FILL_OUT = 2'd2;
localparam MODE_IDLE     = 2'd3;

wire reset = ~resetn;

wire [Nlines*Ndata*Nbits-1:0] fifo_A;
wire [Nlines*Ndata*Nbits-1:0] fifo_B;
wire [Nlines*Nout-1:0]        result_lines;
reg start_d;
reg [1:0] mode_run;
reg active;

wire start_pulse = start & ~start_d;

wire fifo_in_start  = start_pulse && (mode == MODE_FILL_IN);
wire wrapper_start  = start_pulse && (mode == MODE_EXECUTE);
wire fifo_out_start = start_pulse && (mode == MODE_FILL_OUT);

// fifo_in
wire fifo_in_done;
wire fifo_in_valid = active
                   && (mode_run == MODE_FILL_IN)
                   && valid_in
                   && !fifo_in_done;

fifo_in #(
    .Nbits (Nbits),
    .Ndata (Ndata),
    .Nlines(Nlines)
) u_fifo_in (
    .clk       (clk),
    .resetn    (resetn),
    .start     (fifo_in_start),
    .valid     (fifo_in_valid),
    .fill_mode (fill_mode),
    .fill_in   (fill_in),
    .done      (fifo_in_done),
    .OUT_A     (fifo_A),
    .OUT_B     (fifo_B)
);

wire wrapper_done;
//dot_product
dot_product_wrapper #(
    .Nbits  (Nbits),
    .Ndata  (Ndata),
    .Nout   (Nout),
    .Nlines (Nlines)
) u_wrapper (
    .clk   (clk),
    .reset (reset),
    .start (wrapper_start),
    .mode  (exec_mode),
    .A     (fifo_A),
    .B     (fifo_B),
    .done  (wrapper_done),
    .exec_valid_out(exec_valid_out),
    .OUT   (result_lines)
);

wire fifo_out_done;
wire fifo_out_valid;
wire [Nout-1:0] fifo_out_data;
//fifo_out
fifo_out #(
    .Nbits  (Nout),
    .Nlines (Nlines)
) u_fifo_out (
    .clk       (clk),
    .resetn    (resetn),
    .start     (fifo_out_start),
    .DATA      (result_lines),
    .valid_out (fifo_out_valid),
    .done      (fifo_out_done),
    .outdata   (fifo_out_data)
);

wire op_done =
    (mode_run == MODE_FILL_IN)  ? fifo_in_done  :
    (mode_run == MODE_EXECUTE)  ? wrapper_done  :
                                  fifo_out_done;

always @(posedge clk)
begin
    if (!resetn)
    begin
        start_d  <= 1'b0;
        mode_run <= MODE_FILL_IN;
        active   <= 1'b0;
    end
    else
    begin
        start_d <= start;

        if (start_pulse)
        begin
            mode_run <= mode;
	    if (mode != MODE_IDLE)
        active <= 1'b1;
    else
        active <= 1'b0;
        end
        else if (op_done)
        begin
            active <= 1'b0;
        end
    end
end

assign done      = op_done;
assign valid_out = fifo_out_valid;
assign outdata   = fifo_out_data;

endmodule

