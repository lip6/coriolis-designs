module fifo_in #
(
  parameter Nbits = 4,
  parameter Ndata = 4,
  parameter Nlines = 16
)(
  input  wire clk,
  input  wire resetn,

  input  wire start,
  input  wire valid,
  input  wire fill_mode,   // 0 -> B, 1 -> A
  input  wire [7:0] fill_in,

  output reg done,

  output reg [Nlines*Ndata*Nbits-1:0] OUT_A,
  output reg [Nlines*Ndata*Nbits-1:0] OUT_B
);

localparam LINE_BITS  = Ndata*Nbits;
localparam LINE_BYTES = LINE_BITS/8;
localparam TOTAL_BITS = Nlines*LINE_BITS;
localparam ROW_W = (Nlines <= 1) ? 1 : $clog2(Nlines);
localparam BYTE_W = (LINE_BYTES <= 1) ? 1 : $clog2(LINE_BYTES);



reg start_d;

reg [ROW_W-1:0] row;
reg [BYTE_W-1:0] byte_cnt;

wire [LINE_BITS-1:0] current_A;
wire [LINE_BITS-1:0] current_B;

wire [LINE_BITS-1:0] shifted_A;
wire [LINE_BITS-1:0] shifted_B;

assign current_A = OUT_A[row*LINE_BITS +: (LINE_BITS-8)];
assign current_B = OUT_B[row*LINE_BITS +: (LINE_BITS-8)];

assign shifted_A = {current_A[LINE_BITS-9:0], fill_in};
assign shifted_B = {current_B[LINE_BITS-9:0], fill_in};

always @(posedge clk)
begin
    if (!resetn)
    begin
        done     <= 1'b0;

        row      <= 0;
        byte_cnt <= 0;
        start_d  <= 1'b0;

        OUT_A <= {TOTAL_BITS{1'b0}};
        OUT_B <= {TOTAL_BITS{1'b0}};
    end
    else
    begin
        start_d <= start;
        done    <= 1'b0;

        if (start && !start_d)
        begin
            row      <= 0;
            byte_cnt <= 0;

            if (fill_mode)
                OUT_A <= {TOTAL_BITS{1'b0}};
            else
                OUT_B <= {TOTAL_BITS{1'b0}};
        end
        else if (valid)
        begin
            if (fill_mode)
                OUT_A[row*LINE_BITS +: LINE_BITS] <= shifted_A;
            else
                OUT_B[row*LINE_BITS +: LINE_BITS] <= shifted_B;

            if (byte_cnt == LINE_BYTES-1)
            begin
                byte_cnt <= 0;

                if (row == Nlines-1)
                begin
                    done <= 1'b1;
                end
                else
                begin
                    row <= row + 1;
                end
            end
            else
            begin
                byte_cnt <= byte_cnt + 1;
            end
        end
    end
end

endmodule
