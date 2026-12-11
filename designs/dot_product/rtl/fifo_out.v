module fifo_out #
(
    parameter Nbits  = 10,
    parameter Nlines = 16
)
(
    input  wire clk,
    input  wire resetn,

    input  wire start,

    input  wire [Nlines*Nbits-1:0] DATA,

    output reg              valid_out,
    output reg              done,
    output reg [Nbits-1:0]  outdata
);

localparam ROW_W = (Nlines <= 1) ? 1 : $clog2(Nlines);

reg start_d;
reg [ROW_W-1:0] row;

always @(posedge clk)
begin
    if (!resetn)
    begin
        start_d   <= 1'b0;
        row       <= {ROW_W{1'b0}};
        outdata   <= {Nbits{1'b0}};
        valid_out <= 1'b0;
        done      <= 1'b0;
    end
    else
    begin
        start_d <= start;
        done    <= 1'b0;

        if (start && !start_d)
        begin
            row       <= {ROW_W{1'b0}};
            outdata   <= DATA[0 +: Nbits];
            valid_out <= 1'b1;
        end
        else if (valid_out)
        begin
            if (row == Nlines-1)
            begin
                valid_out <= 1'b0;
                done      <= 1'b1;
            end
            else
            begin
                row     <= row + 1'b1;
                outdata <= DATA[(row+1)*Nbits +: Nbits];
            end
        end
    end
end

endmodule
