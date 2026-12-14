architecture arc of ent is

    signal a : std_logic_vector(7 downto 0);
    signal b : std_logic_vector(7 downto 0);

    procedure rst_procedure is

      attribute mark_debug of wr_en        : signal is "true";
      attribute mark_debug of almost_empty : signal is "true";
      attribute mark_debug of full         : signal is "true";

    begin
    end procedure;

begin

    proc_p : process (clk_i, rst_n_i)
        procedure rst_procedure is

          attribute mark_debug of wr_en        : signal is "true";
          attribute mark_debug of almost_empty : signal is "true";
          attribute mark_debug of full         : signal is "true";

        begin
        end procedure;

        procedure rst_procedure is

          attribute mark_debug of wr_en        : signal is "true";
          attribute mark_debug of almost_empty : signal is "true";
          attribute mark_debug of full         : signal is "true";

        begin
        end procedure;

        procedure rst_procedure is

          attribute mark_debug of wr_en        : signal is "true";
          attribute mark_debug of almost_empty : signal is "true";
          attribute mark_debug of full         : signal is "true";

        begin
        end procedure;

    begin
    end process proc_p;

end architecture arc;

package body my_package is

  procedure rst_procedure is

    attribute mark_debug of wr_en        : signal is "true";
    attribute mark_debug of almost_empty : signal is "true";
    attribute mark_debug of full         : signal is "true";

  begin
  end procedure;

  procedure rst_procedure is

    attribute mark_debug of wr_en        : signal is "true";
    attribute mark_debug of almost_empty : signal is "true";
    attribute mark_debug of full         : signal is "true";

  begin
  end procedure;

  -- Checking nested subprograms are only analyzed once
  procedure outer_sub is

    attribute mark_debug of o_short_s       : signal is "true";
    attribute mark_debug of o_medium_name_s : signal is "true";

    procedure middle_sub is

      attribute mark_debug of m_short_s       : signal is "true";
      attribute mark_debug of m_medium_name_s : signal is "true";

      procedure inner_sub is

        attribute mark_debug of short_s       : signal is "true";
        attribute mark_debug of medium_name_s : signal is "true";

      begin
      end procedure;

    begin
    end procedure;

  begin
  end procedure outer_sub;

end package body;
