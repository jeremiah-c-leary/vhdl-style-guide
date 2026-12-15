
architecture rtl of fifo is

begin

  -- Valid formatting
  connect_ports(
    port_1 => data,
    port_2 => enable,
    port_3 => overflow,
    port_4 => underflow
  );

  -- Invalid formatting

  process
  begin

    connect_ports(
      port_1   => data,
      port_2=> enable,
      port_3 => overflow,
      port_4       => underflow
    );

  end process;

  connect_ports(
    port_1=> data,
    port_2 => enable,
    port_3     => overflow,
    port_4   => underflow
  );

  connect_ports(port_1 => data,
                port_2 => enable,
                port_3 => overflow,
                port_4 => underflow
  );

  -- A named association next to the end of an aggregate is not on its own line.
  start_pkt(x"3", CMD, x"2", x"00000030",
    extras => (0 => x"0000000A", 1 => x"0000000B",
      others => (others => '0')), n_ex => 3);

  -- Align the single associations, but leave the two sharing a line alone.
  connect_ports(
    left => x, -- keep aligning single associations before comments
    first => a, second => b,
    longer => (0 => c, others => d)
  );

end architecture;
