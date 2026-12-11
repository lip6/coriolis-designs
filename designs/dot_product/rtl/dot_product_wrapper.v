module dot_product_wrapper #
(
    parameter Nbits  = 4,
    parameter Ndata  = 4,
    parameter Nout   = 10,
    parameter Nlines = 16
)
(
    input  wire clk,
    input  wire reset,
    input  wire start,
    input  wire [1:0] mode,
    input  wire [Nlines*Ndata*Nbits-1:0] A,
    input  wire [Nlines*Ndata*Nbits-1:0] B,

    output wire exec_valid_out,
    output reg  done,
    output reg [Nlines*Nout-1:0] OUT
);

    localparam MODE_COMB = 2'd0;
    localparam MODE_PIPE = 2'd1;
    localparam MODE_MAC  = 2'd2;
    localparam MODE_MAC_ALT = 2'd3;

    // -----------------------------
    localparam S_IDLE  = 2'd0;
    localparam S_PRIME = 2'd1;
    localparam S_RUN   = 2'd2;
    localparam S_DONE  = 2'd3;

    localparam ROW_W = (Nlines <= 1) ? 1 : $clog2(Nlines + 1);

    reg [1:0] state;
    reg [1:0] mode_run;

    reg [ROW_W-1:0] row_in;
    reg [ROW_W-1:0] row_out;

    reg [Ndata*Nbits-1:0] A_buf;
    reg [Ndata*Nbits-1:0] B_buf;

    reg issue_valid;

    reg start_d;
    wire start_pulse = start & ~start_d;


    wire valid_comb_in = issue_valid && (mode_run == MODE_COMB);
    wire valid_pipe_in = issue_valid && (mode_run == MODE_PIPE);
    wire valid_mac_in  = issue_valid && ((mode_run == MODE_MAC)|| (mode_run == MODE_MAC_ALT));

    wire [Nout-1:0] comb_out;
    wire            comb_valid_out;
    wire            comb_ready_in;

    dot_product_comb #(
        .Nbits   (Nbits),
        .Ndata   (Ndata),
        .OUTbits (Nout)
    ) u_comb (
        .A         (A_buf),
        .B         (B_buf),
        .valid_in  (valid_comb_in),
        .valid_out (comb_valid_out),
        .ready_in  (comb_ready_in),
        .out       (comb_out)
    );

    wire [Nout-1:0] pipe_out;
    wire            pipe_valid_out;
    wire            pipe_ready_in;

    dot_product_pipe #(
        .Nbits    (Nbits),
        .ACC_BITS (Nout)
    ) u_pipe (
        .clk       (clk),
        .reset     (reset),
        .A         (A_buf),
        .B         (B_buf),
        .valid_in  (valid_pipe_in),
        .valid_out (pipe_valid_out),
        .ready_in  (pipe_ready_in),
        .out       (pipe_out)
    );

    wire [Nout-1:0] mac_out;
    wire            mac_valid_out;
    wire            mac_ready_in;

    dot_product_mac #(
        .Nbits (Nbits),
        .Ndata (Ndata)
    ) u_mac (
        .clk       (clk),
        .reset     (reset),
        .A         (A_buf),
        .B         (B_buf),
        .valid_in  (valid_mac_in),
        .valid_out (mac_valid_out),
        .ready_in  (mac_ready_in),
        .out       (mac_out)
    );

    wire [Nout-1:0] result =
        (mode_run == MODE_COMB) ? comb_out :
        (mode_run == MODE_PIPE) ? pipe_out :
                                  mac_out;

    wire result_valid =
        (mode_run == MODE_COMB) ? comb_valid_out :
        (mode_run == MODE_PIPE) ? pipe_valid_out :
                                  mac_valid_out;

    wire result_ready_raw =
        (mode_run == MODE_COMB) ? comb_ready_in :
        (mode_run == MODE_PIPE) ? pipe_ready_in :
                                  mac_ready_in;

    wire can_issue =
        ((mode_run == MODE_MAC) || (mode_run == MODE_MAC_ALT )) ? (result_ready_raw && !issue_valid)
                               :  result_ready_raw;

    wire start_ready =
        (mode == MODE_COMB) ? comb_ready_in :
        (mode == MODE_PIPE) ? pipe_ready_in :
                              (mac_ready_in && !issue_valid);

    always @(posedge clk)
    begin
        if (reset)
        begin
            state      <= S_IDLE;
            mode_run   <= MODE_COMB;
            row_in     <= {ROW_W{1'b0}};
            row_out    <= {ROW_W{1'b0}};
            A_buf      <= {(Ndata*Nbits){1'b0}};
            B_buf      <= {(Ndata*Nbits){1'b0}};
            issue_valid<= 1'b0;
            start_d    <= 1'b0;
            done       <= 1'b0;
	    OUT <= {(Nlines*Nout){1'b0}};
    end
        else
        begin
            start_d     <= start;
            issue_valid <= 1'b0;
            done        <= (state == S_DONE);

            case (state)

                S_IDLE:
                begin
                    if (start_pulse)
                    begin
                        mode_run <= mode;
                        row_in   <= {ROW_W{1'b0}};
                        row_out  <= {ROW_W{1'b0}};
                        done     <= 1'b0;

                        if (start_ready)
                        begin
                            A_buf <= A[0 +: Ndata*Nbits];
			    B_buf <= B[0 +: Ndata*Nbits];
			    issue_valid <= 1'b1;
                            row_in      <= {{(ROW_W-1){1'b0}}, 1'b1};
                            state       <= S_RUN;
                        end
                        else
                        begin
                            state <= S_PRIME;
                        end
                    end
                end

                S_PRIME:
                begin
                    if ((row_in < Nlines) && can_issue)
                    begin
                        A_buf <= A[row_in*(Ndata*Nbits) +: (Ndata*Nbits)];
			B_buf <= B[row_in*(Ndata*Nbits) +: (Ndata*Nbits)];
			issue_valid <= 1'b1;
                        row_in      <= row_in + 1'b1;
                        state       <= S_RUN;
                    end
                end

                S_RUN:
                begin
                    if (result_valid)
                    begin
			    OUT[row_out*Nout +: Nout] <= result;
                        if (row_out == Nlines-1)
                        begin
                            done  <= 1'b1;
                            state <= S_DONE;
                        end

                        row_out <= row_out + 1'b1;
                    end

                    if ((row_in < Nlines) && can_issue)
                    begin
			A_buf <= A[row_in*(Ndata*Nbits) +: (Ndata*Nbits)];
			B_buf <= B[row_in*(Ndata*Nbits) +: (Ndata*Nbits)];
                        issue_valid <= 1'b1;
                        row_in      <= row_in + 1'b1;
                    end
                end

                S_DONE:
                begin
                    done <= 1'b1;

                    if (!start)
                        state <= S_IDLE;
                end

                default:
                begin
                    state <= S_IDLE;
                end
            endcase
        end
    end

assign  exec_valid_out = result_valid;
endmodule

