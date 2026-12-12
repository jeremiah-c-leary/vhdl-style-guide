
architecture RTL of FIFO is

  function func_1 (a : integer) return integer is
    constant c : integer;
    variable v : integer;
    file     f : something;
    alias    a is name;
  begin
  end function func1;

  function func_1 (a : integer) return integer is
    constant c : integer;
    variable v : integer;
    file     f : something;
    alias    a is name;

    -- Checking exclusions
    constant   c_abc : integer;
    function my_func return integer is
      constant c_abc : integer;
    begin
    end function;
    constant   c_abc : integer;
    type       flag_pt is protected body
      variable flag : boolean;
    end protected body;

  begin
  end function func1;

  procedure proc_1 (a : integer) is
    constant  c : integer;
    variable   v : integer;
    file f : something;
    alias a is name;
  begin
  end procedure proc_1;

  -- Checking nested subprograms are only analyzed once
  function outer_sub return integer is

    variable a : natural;
    constant b : natural;

    function middle_sub return integer is

      variable a : natural;
      constant b : natural;

      function inner_sub return integer is

        variable a : natural;
        constant b : natural;

      begin
      end function;

    begin
    end function;

  begin
  end function outer_sub;

begin

end architecture RTL;
