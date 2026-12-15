
  -- synthesis translate_on
architecture rtl of fifo is

  -- synopsys something
  alias designator is name;

-- Random comment
  alias designator is name;

  -- altera something
  alias designator is name;

-- xilinx something

begin
  -- RTL_SYNTHESIS ON
end architecture rtl;
    -- synthesis translate_off

architecture rtl of pragma is

  -- synthesis translate_off
  signal wr_en : std_logic;
  signal rd_en : std_logic;
  -- synthesis translate_on

begin

  test_process : process (clk) is
  begin

    if rising_edge(clk) then

      case reset is

        when '0' =>

          -- synthesis translate_off
          null;
          -- synthesis translate_on

        when others =>

          -- synthesis translate_off
          null;
          -- synthesis translate_on

      end case;

      if (reset = '0') then

        -- synthesis translate_off
        null;
        -- synthesis translate_on

      end if;
    end if;

    -- synthesis translate_off
    null;
    -- synthesis translate_on

  end process test_process;

end architecture rtl;
