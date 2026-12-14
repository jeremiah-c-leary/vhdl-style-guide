
architecture RTL of ENTITY_NAME is

begin

  process
  begin

    PROC_LABEL : proc(a, b, c);

    PROC_LABEL : proc;

    proc(a, b, c);

    proc(x"1", d"5", o"X");

    proc;

  end process;

end architecture RTL;

-- Check function calls, nested parentheses and sized bit string literals

architecture RTL of ENTITY_NAME is

begin

  process
  begin

    proc(f(x, y), z);

    proc(z, (2 * (n + 1) + m) mod 2);

    proc(16x"F", 8ux"F");

  end process;

end architecture RTL;
